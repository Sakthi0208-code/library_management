
import frappe
from frappe.model.document import Document
from frappe.utils import today, add_days, getdate


class BookIssue(Document):

    def validate(self):

        # Automatically set issue date
        if not self.issue_date:
            self.issue_date = today()

        # Standard borrowing period: 7 days
        self.due_date = add_days(self.issue_date, 7)

        # Validate book
        if not self.book:
            frappe.throw("Please select a Book")

        if not frappe.db.exists("Book", self.book):
            frappe.throw("Selected Book does not exist")

        # Validate member
        if not self.member:
            frappe.throw("Please select a Member")

        if not frappe.db.exists("Member", self.member):
            frappe.throw("Selected Member does not exist")

        # Validate dates
        if getdate(self.due_date) < getdate(self.issue_date):
            frappe.throw("Due Date cannot be earlier than Issue Date")

        if not self.issue_status:
            self.issue_status = "Issued"

    def before_submit(self):

        # Check member status
        member_status = frappe.db.get_value(
            "Member",
            self.member,
            "status"
        )

        if member_status != "Active":
            frappe.throw("Inactive members cannot borrow books")

        # Check available copies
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

        # Restore copies only if book has not been returned
        if self.issue_status in ["Issued", "Overdue"]:

            book = frappe.get_doc("Book", self.book)

            book.available_copies += 1
            book.save(ignore_permissions=True)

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
            frappe.throw(
                "Available copies cannot exceed total copies"
            )

        # Restore available copies
        book.available_copies += 1
        book.save(ignore_permissions=True)

        # Update return information
        self.db_set({
            "issue_status": "Returned",
            "return_data": today()
        })
