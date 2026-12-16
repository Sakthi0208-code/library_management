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
            category,
            COUNT(name) AS book_count
        FROM `tabBook`
        GROUP BY category
        ORDER BY book_count DESC
        """,
        as_dict=True,
    )

    return {
        "labels": [row.category or _("Uncategorized") for row in data],
        "datasets": [
            {
                "name": _("Books"),
                "values": [row.book_count for row in data],
            }
        ],
        "type": "bar",
    }