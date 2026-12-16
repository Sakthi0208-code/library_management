import frappe
from frappe import _
from frappe.utils.dashboard import cache_source


@frappe.whitelist()
@cache_source
def get(
    chart_name=None,
    chart=None,
    no_cache=None,
    filters=None,
    from_date=None,
    to_date=None,
    timespan=None,
    time_interval=None,
    heatmap_year=None,
):
    data = frappe.db.sql(
        """
        SELECT
            DATE_FORMAT(issue_date, '%Y-%m') AS issue_month,
            COUNT(name) AS issue_count
        FROM `tabBook Issue`
        WHERE docstatus = 1
          AND issue_date IS NOT NULL
        GROUP BY DATE_FORMAT(issue_date, '%Y-m')
        ORDER BY issue_month
        """,
        as_dict=True,
    )

    return {
        "labels": [row.issue_month for row in data],
        "datasets": [
            {
                "name": _("Monthly Issues"),
                "values": [row.issue_count for row in data],
            }
        ],
        "type": "line",
    }