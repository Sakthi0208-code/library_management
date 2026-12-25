import frappe
from frappe import _


def execute(filters=None):
    filters = frappe._dict(filters or {})

    columns = get_columns()
    conditions, values = get_conditions(filters)
    data = get_data(conditions, values)

    return columns, data


def get_columns():
    return [
        {
            "label": _("Payment ID"),
            "fieldname": "payment_id",
            "fieldtype": "Link",
            "options": "Fine Payment",
            "width": 160
        },
        {
            "label": _("Book Issue"),
            "fieldname": "book_issue",
            "fieldtype": "Link",
            "options": "Book Issue",
            "width": 150
        },
        {
            "label": _("Member"),
            "fieldname": "member",
            "fieldtype": "Link",
            "options": "Member",
            "width": 150
        },
        {
            "label": _("Member Name"),
            "fieldname": "member_name",
            "fieldtype": "Data",
            "width": 160
        },
        {
            "label": _("Book Name"),
            "fieldname": "book_name",
            "fieldtype": "Data",
            "width": 180
        },
        {
            "label": _("Payment Date"),
            "fieldname": "payment_date",
            "fieldtype": "Date",
            "width": 120
        },
        {
            "label": _("Amount Paid"),
            "fieldname": "amount_paid",
            "fieldtype": "Currency",
            "width": 120
        },
        {
            "label": _("Payment Mode"),
            "fieldname": "payment_mode",
            "fieldtype": "Data",
            "width": 130
        },
        {
            "label": _("Reference Number"),
            "fieldname": "reference_number",
            "fieldtype": "Data",
            "width": 150
        },
        {
            "label": _("Document Status"),
            "fieldname": "document_status",
            "fieldtype": "Data",
            "width": 110
        }
    ]


def get_conditions(filters):
    conditions = ["1=1"]
    values = {}

    if filters.get("member"):
        conditions.append("fp.member = %(member)s")
        values["member"] = filters.member

    if filters.get("book_issue"):
        conditions.append("fp.book_issue = %(book_issue)s")
        values["book_issue"] = filters.book_issue

    if filters.get("payment_mode"):
        conditions.append("fp.payment_mode = %(payment_mode)s")
        values["payment_mode"] = filters.payment_mode

    if filters.get("from_date"):
        conditions.append("fp.payment_date >= %(from_date)s")
        values["from_date"] = filters.from_date

    if filters.get("to_date"):
        conditions.append("fp.payment_date <= %(to_date)s")
        values["to_date"] = filters.to_date

    return " AND ".join(conditions), values


def get_data(conditions, values):
    return frappe.db.sql(
        f"""
        SELECT
            fp.name AS payment_id,
            fp.book_issue,
            fp.member,
            fp.member_name,
            fp.book_name,
            fp.payment_date,
            fp.amount_paid,
            fp.payment_mode,
            fp.reference_number,
            CASE
                WHEN fp.docstatus = 0 THEN 'Draft'
                WHEN fp.docstatus = 1 THEN 'Submitted'
                WHEN fp.docstatus = 2 THEN 'Cancelled'
            END AS document_status
        FROM `tabFine Payment` fp
        WHERE {conditions}
        ORDER BY fp.payment_date DESC, fp.creation DESC
        """,
        values,
        as_dict=True
    )