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
            issue_status,
            COUNT(name) AS issue_count
        FROM `tabBook Issue`
        WHERE docstatus = 1
        GROUP BY issue_status
        ORDER BY issue_status
        """,
        as_dict=True,
    )

    return {
        "labels": [row.issue_status for row in data],
        "datasets": [
            {
                "name": _("Book Issues"),
                "values": [row.issue_count for row in data],
            }
        ],
        "type": "bar",
    }