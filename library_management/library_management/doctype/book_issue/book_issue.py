import frappe
from frappe.model.document import Document
from frappe.utils import today, add_days, getdate, flt


class BookIssue(Document):

    def validate(self):

        if not self.issue_date:
            self.issue_date = today()

        borrowing_days = frappe.db.get_single_value(
            "Library Settings",
            "default_borrowing_days"
        ) or 7

        if borrowing_days <= 0:
            frappe.throw("Borrowing duration must be greater than zero")

        # Set due date only once. Do not overwrite an existing due date.
        if not self.due_date:
            self.due_date = add_days(
                self.issue_date,
                borrowing_days
            )

        if not self.book or not frappe.db.exists("Book", self.book):
            frappe.throw("Please select a valid Book")

        if not self.member or not frappe.db.exists("Member", self.member):
            frappe.throw("Please select a valid Member")

        if getdate(self.due_date) < getdate(self.issue_date):
            frappe.throw("Due Date cannot be earlier than Issue Date")

        if not self.issue_status:
            self.issue_status = "Issued"

    def before_submit(self):

        member = frappe.db.get_value(
            "Member",
            self.member,
            ["status", "membership_type"],
            as_dict=True
        )

        if not member:
            frappe.throw("Member does not exist")

        if member.status != "Active":
            frappe.throw("Inactive members cannot borrow books")

        borrowing_limits = {
            "Normal": 4,
            "Premium": 10
        }

        maximum_books = borrowing_limits.get(member.membership_type)

        if maximum_books is None:
            frappe.throw("Invalid Membership Type")

        active_books = frappe.db.count(
            "Book Issue",
            filters={
                "member": self.member,
                "docstatus": 1,
                "issue_status": ["in", ["Issued", "Overdue"]]
            }
        )

        if active_books >= maximum_books:
            frappe.throw(
                f"{member.membership_type} members can borrow "
                f"a maximum of {maximum_books} books. "
                f"This member currently has {active_books} active books."
            )

        duplicate_issue = frappe.db.exists(
            "Book Issue",
            {
                "member": self.member,
                "book": self.book,
                "docstatus": 1,
                "issue_status": ["in", ["Issued", "Overdue"]]
            }
        )

        if duplicate_issue:
            frappe.throw(
                "This member has already borrowed this book "
                "and has not returned it yet."
            )

        available_copies = frappe.db.get_value(
            "Book",
            self.book,
            "available_copies"
        )

        if available_copies is None or available_copies <= 0:
            frappe.throw("No copies are currently available")

        if self.issue_status == "Returned":
            frappe.throw("A new issue cannot have Returned status")

        self.issue_status = "Issued"

    def on_submit(self):

        book = frappe.get_doc("Book", self.book)
        book.available_copies -= 1
        book.save(ignore_permissions=True)

    def on_cancel(self):

        if self.issue_status in ["Issued", "Overdue"]:
            book = frappe.get_doc("Book", self.book)
            book.available_copies += 1
            book.save(ignore_permissions=True)

    def calculate_fine(self, calculation_date=None):

        settings = frappe.get_single("Library Settings")

        enabled = settings.enable_fine
        rate = flt(settings.fine_per_day)

        if not enabled or not self.due_date:
            return {
                "overdue_days": 0,
                "fine_amount": 0
            }

        end_date = getdate(calculation_date or today())
        due_date = getdate(self.due_date)

        overdue_days = max(0, (end_date - due_date).days)
        fine_amount = flt(overdue_days * rate, 2)

        return {
            "overdue_days": overdue_days,
            "fine_amount": fine_amount
        }

    def update_fine_details(self, calculation_date=None):

        result = self.calculate_fine(calculation_date)

        fine_amount = result["fine_amount"]
        paid_amount = flt(self.paid_amount)

        outstanding = max(0, fine_amount - paid_amount)

        if fine_amount <= 0:
            payment_status = "Not Applicable"
        elif outstanding <= 0:
            payment_status = "Paid"
        elif paid_amount > 0:
            payment_status = "Partially Paid"
        else:
            payment_status = "Unpaid"

        self.db_set({
            "overdue_days": result["overdue_days"],
            "fine_amount": fine_amount,
            "outstanding_amount": outstanding,
            "payment_status": payment_status
        })

    @frappe.whitelist()
    def return_book(self):

        if self.docstatus != 1:
            frappe.throw("Only submitted issues can be returned")

        if self.issue_status == "Returned":
            frappe.throw("This book has already been returned")

        if self.issue_status not in ["Issued", "Overdue"]:
            frappe.throw("This issue is not currently active")

        book = frappe.get_doc("Book", self.book)

        if book.available_copies >= book.total_copies:
            frappe.throw("Available copies cannot exceed total copies")

        return_date = today()

        # Calculate fine using the actual return date.
        result = self.calculate_fine(return_date)

        fine_amount = result["fine_amount"]
        paid_amount = flt(self.paid_amount)
        outstanding = max(0, fine_amount - paid_amount)

        if fine_amount <= 0:
            payment_status = "Not Applicable"
        elif outstanding <= 0:
            payment_status = "Paid"
        elif paid_amount > 0:
            payment_status = "Partially Paid"
        else:
            payment_status = "Unpaid"

        # Restore stock and update the issue in the same request transaction.
        book.available_copies += 1
        book.save(ignore_permissions=True)

        self.db_set({
            "issue_status": "Returned",
            "return_data": return_date,
            "overdue_days": result["overdue_days"],
            "fine_amount": fine_amount,
            "outstanding_amount": outstanding,
            "payment_status": payment_status
        })