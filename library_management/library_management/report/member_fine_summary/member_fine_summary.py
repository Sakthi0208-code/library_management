
import frappe
from frappe import _


def execute(filters=None):
    filters = frappe._dict(filters or {})

    conditions, values = get_conditions(filters)

    columns = get_columns()
    data = get_data(conditions, values)

    return columns, data


def get_columns():
    return [
        {
            "label": _("Member"),
            "fieldname": "member",
            "fieldtype": "Link",
            "options": "Member",
            "width": 180
        },
        {
            "label": _("Member Name"),
            "fieldname": "member_name",
            "fieldtype": "Data",
            "width": 180
        },
        {
            "label": _("Total Fine"),
            "fieldname": "total_fine",
            "fieldtype": "Currency",
            "width": 130
        },
        {
            "label": _("Collected"),
            "fieldname": "total_paid",
            "fieldtype": "Currency",
            "width": 130
        },
        {
            "label": _("Outstanding"),
            "fieldname": "outstanding",
            "fieldtype": "Currency",
            "width": 130
        },
        {
            "label": _("Total Issues"),
            "fieldname": "total_issues",
            "fieldtype": "Int",
            "width": 110
        },
        {
            "label": _("Paid Issues"),
            "fieldname": "paid_issues",
            "fieldtype": "Int",
            "width": 110
        },
        {
            "label": _("Unpaid Issues"),
            "fieldname": "unpaid_issues",
            "fieldtype": "Int",
            "width": 110
        },
        {
            "label": _("Partially Paid"),
            "fieldname": "partial_issues",
            "fieldtype": "Int",
            "width": 120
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
            bi.member,
            bi.member_name,

            COALESCE(SUM(bi.fine_amount), 0) AS total_fine,
            COALESCE(SUM(bi.paid_amount), 0) AS total_paid,
            COALESCE(SUM(bi.outstanding_amount), 0) AS outstanding,

            COUNT(bi.name) AS total_issues,

            SUM(
                CASE
                    WHEN bi.payment_status = 'Paid'
                    THEN 1 ELSE 0
                END
            ) AS paid_issues,

            SUM(
                CASE
                    WHEN bi.payment_status = 'Unpaid'
                    THEN 1 ELSE 0
                END
            ) AS unpaid_issues,

            SUM(
                CASE
                    WHEN bi.payment_status = 'Partially Paid'
                    THEN 1 ELSE 0
                END
            ) AS partial_issues

        FROM `tabBook Issue` bi

        WHERE {conditions}

        GROUP BY
            bi.member,
            bi.member_name

        ORDER BY
            outstanding DESC,
            total_fine DESC
        """,
        values,
        as_dict=True
    )
