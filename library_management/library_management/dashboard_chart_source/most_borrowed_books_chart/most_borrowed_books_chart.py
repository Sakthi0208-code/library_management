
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
            b.book_name AS book_name,
            COUNT(bi.name) AS borrow_count
        FROM `tabBook Issue` bi
        INNER JOIN `tabBook` b ON b.name = bi.book
        WHERE bi.docstatus = 1
          AND bi.book IS NOT NULL
        GROUP BY b.name, b.book_name
        ORDER BY borrow_count DESC
        LIMIT 10
        """,
        as_dict=True,
    )

    return {
        "labels": [row.book_name for row in data],
        "datasets": [
            {
                "name": _("Times Borrowed"),
                "values": [row.borrow_count for row in data],
            }
        ],
        "type": "bar",
    }
