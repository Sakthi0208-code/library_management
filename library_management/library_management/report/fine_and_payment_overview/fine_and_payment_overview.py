
import frappe
from frappe import _
from frappe.utils import flt


def execute(filters=None):
    filters = frappe._dict(filters or {})

    columns = get_columns()
    conditions, values = get_conditions(filters)

    data = get_data(conditions, values)
    summary = get_summary(conditions, values)

    return columns, data, None, None, summary


def get_columns():
    return [
        {
            "label": _("Book Issue"),
            "fieldname": "book_issue",
            "fieldtype": "Link",
            "options": "Book Issue",
            "width": 150
        },
        {
            "label": _("Member"),
            "fieldname": "member_name",
            "fieldtype": "Data",
            "width": 150
        },
        {
            "label": _("Book"),
            "fieldname": "book_name",
            "fieldtype": "Data",
            "width": 180
        },
        {
            "label": _("Return Date"),
            "fieldname": "return_date",
            "fieldtype": "Date",
            "width": 110
        },
        {
            "label": _("Overdue Days"),
            "fieldname": "overdue_days",
            "fieldtype": "Int",
            "width": 100
        },
        {
            "label": _("Fine Amount"),
            "fieldname": "fine_amount",
            "fieldtype": "Currency",
            "width": 120
        },
        {
            "label": _("Paid Amount"),
            "fieldname": "paid_amount",
            "fieldtype": "Currency",
            "width": 120
        },
        {
            "label": _("Outstanding"),
            "fieldname": "outstanding_amount",
            "fieldtype": "Currency",
            "width": 120
        },
        {
            "label": _("Payment Status"),
            "fieldname": "payment_status",
            "fieldtype": "Data",
            "width": 130
        }
    ]


def get_conditions(filters):
    conditions = [
        "bi.docstatus = 1",
        "bi.fine_amount > 0"
    ]

    values = {}

    if filters.get("member"):
        conditions.append("bi.member = %(member)s")
        values["member"] = filters.member

    if filters.get("payment_status"):
        conditions.append(
            "bi.payment_status = %(payment_status)s"
        )
        values["payment_status"] = filters.payment_status

    if filters.get("from_date"):
        conditions.append(
            "bi.return_data >= %(from_date)s"
        )
        values["from_date"] = filters.from_date

    if filters.get("to_date"):
        conditions.append(
            "bi.return_data <= %(to_date)s"
        )
        values["to_date"] = filters.to_date

    return " AND ".join(conditions), values


def get_data(conditions, values):
    return frappe.db.sql(
        f"""
        SELECT
            bi.name AS book_issue,
            bi.member_name,
            bi.book_name,
            bi.return_data AS return_date,
            bi.overdue_days,
            bi.fine_amount,
            bi.paid_amount,
            bi.outstanding_amount,
            bi.payment_status
        FROM `tabBook Issue` bi
        WHERE {conditions}
        ORDER BY bi.return_data DESC, bi.modified DESC
        """,
        values,
        as_dict=True
    )


def get_summary(conditions, values):
    totals = frappe.db.sql(
        f"""
        SELECT
            COALESCE(SUM(bi.fine_amount), 0) AS total_fine,
            COALESCE(SUM(bi.paid_amount), 0) AS total_paid,
            COALESCE(SUM(bi.outstanding_amount), 0) AS outstanding,

            SUM(
                CASE
                    WHEN bi.payment_status = 'Paid'
                    THEN 1 ELSE 0
                END
            ) AS paid_count,

            SUM(
                CASE
                    WHEN bi.payment_status = 'Partially Paid'
                    THEN 1 ELSE 0
                END
            ) AS partial_count,

            SUM(
                CASE
                    WHEN bi.payment_status = 'Unpaid'
                    THEN 1 ELSE 0
                END
            ) AS unpaid_count

        FROM `tabBook Issue` bi
        WHERE {conditions}
        """,
        values,
        as_dict=True
    )[0]

    return [
        {
            "label": _("Total Fine"),
            "value": flt(totals.total_fine),
            "indicator": "Blue",
            "datatype": "Currency"
        },
        {
            "label": _("Total Collected"),
            "value": flt(totals.total_paid),
            "indicator": "Green",
            "datatype": "Currency"
        },
        {
            "label": _("Outstanding"),
            "value": flt(totals.outstanding),
            "indicator": "Red",
            "datatype": "Currency"
        },
        {
            "label": _("Paid Issues"),
            "value": totals.paid_count or 0,
            "datatype": "Int"
        },
        {
            "label": _("Partially Paid"),
            "value": totals.partial_count or 0,
            "datatype": "Int"
        },
        {
            "label": _("Unpaid Issues"),
            "value": totals.unpaid_count or 0,
            "datatype": "Int"
        }
    ]
