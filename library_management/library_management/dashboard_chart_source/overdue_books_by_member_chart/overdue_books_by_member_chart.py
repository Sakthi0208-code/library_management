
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
            m.member_name AS member_name,
            COUNT(bi.name) AS overdue_count
        FROM `tabBook Issue` bi
        INNER JOIN `tabMember` m ON m.name = bi.member
        WHERE bi.docstatus = 1
          AND bi.issue_status = 'Overdue'
        GROUP BY bi.member, m.member_name
        ORDER BY overdue_count DESC
        LIMIT 10
        """,
        as_dict=True,
    )

    return {
        "labels": [row.member_name for row in data],
        "datasets": [
            {
                "name": _("Overdue Books"),
                "values": [row.overdue_count for row in data],
            }
        ],
        "type": "bar",
    }
