import frappe
from frappe.utils import today, getdate


def update_overdue_books():
    """Update overdue status and fine estimates for active book issues."""

    active_issues = frappe.get_all(
        "Book Issue",
        filters={
            "docstatus": 1,
            "issue_status": ["in", ["Issued", "Overdue"]]
        },
        pluck="name"
    )

    for issue_name in active_issues:
        issue = frappe.get_doc("Book Issue", issue_name)

        if getdate(today()) > getdate(issue.due_date):
            issue.db_set("issue_status", "Overdue")

        issue.update_fine_details()

    frappe.logger("library_management").info(
        f"Updated overdue status and fines for {len(active_issues)} issues"
    )