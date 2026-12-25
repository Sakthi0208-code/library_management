import frappe
from frappe.model.document import Document
from frappe.utils import flt, today


class FinePayment(Document):

    def validate(self):
        if not self.payment_date:
            self.payment_date = today()

        if flt(self.amount_paid) <= 0:
            frappe.throw("Payment amount must be greater than zero")

        if not self.book_issue:
            frappe.throw("Please select a Book Issue")

        issue = frappe.get_doc("Book Issue", self.book_issue)

        if issue.docstatus != 1:
            frappe.throw("Only submitted Book Issues are accepted")

        if issue.issue_status != "Returned":
            frappe.throw(
                "Fine payments are accepted only after the book is returned"
            )

        self.member = issue.member

    def before_submit(self):
        issue = frappe.get_doc("Book Issue", self.book_issue)

        outstanding = flt(issue.outstanding_amount)

        if flt(self.amount_paid) > outstanding:
            frappe.throw(
                f"Payment exceeds the outstanding fine of {outstanding}"
            )

    def on_submit(self):
        issue = frappe.get_doc("Book Issue", self.book_issue)

        paid = flt(issue.paid_amount) + flt(self.amount_paid)
        outstanding = max(0, flt(issue.fine_amount) - paid)

        if outstanding == 0:
            status = "Paid"
        elif paid > 0:
            status = "Partially Paid"
        else:
            status = "Unpaid"

        issue.db_set({
            "paid_amount": paid,
            "outstanding_amount": outstanding,
            "payment_status": status
        })

    def on_cancel(self):
        issue = frappe.get_doc("Book Issue", self.book_issue)

        paid = max(0, flt(issue.paid_amount) - flt(self.amount_paid))
        outstanding = max(0, flt(issue.fine_amount) - paid)

        if outstanding == 0:
            status = "Paid"
        elif paid > 0:
            status = "Partially Paid"
        elif flt(issue.fine_amount) > 0:
            status = "Unpaid"
        else:
            status = "Not Applicable"

        issue.db_set({
            "paid_amount": paid,
            "outstanding_amount": outstanding,
            "payment_status": status
        })