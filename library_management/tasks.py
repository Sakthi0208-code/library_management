import frappe
from frappe.utils import today


def update_overdue_books():

    overdue_issues = frappe.get_all(
        "Book Issue",
        filters={
            "docstatus": 1,
            "issue_status": "Issued",
            "due_date": ["<", today()]
        },
        fields=["name", "book", "member", "due_date"]
    )

    for issue in overdue_issues:
        frappe.db.set_value(
            "Book Issue",
            issue.name,
            "issue_status",
            "Overdue"
        )

    frappe.db.commit()

    print(f"Overdue records updated: {len(overdue_issues)}")