
import frappe
from frappe.model.document import Document
from frappe.utils import today


class Member(Document):

    def before_insert(self):
        if not self.membership_date:
            self.membership_date = today()

        if not self.status:
            self.status = "Active"

    def validate(self):
        if not self.member_name:
            frappe.throw("Member Name is required")

        if self.email:
            frappe.utils.validate_email_address(
                self.email,
                throw=True
            )

        if self.status not in ["Active", "Inactive"]:
            frappe.throw("Invalid Member Status")
