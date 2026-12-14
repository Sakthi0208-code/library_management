
frappe.provide("frappe.dashboards.chart_sources");

frappe.dashboards.chart_sources["Overdue Books by Member Chart"] = {
    method: "library_management.library_management.dashboard_chart_source.overdue_books_by_member_chart.overdue_books_by_member_chart.get",
    filters: []
};
