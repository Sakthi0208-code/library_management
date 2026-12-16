frappe.provide("frappe.dashboards.chart_sources");

frappe.dashboards.chart_sources["Book Issue Status Chart"] = {
    method: "library_management.library_management.dashboard_chart_source.book_issue_status_chart.book_issue_status_chart.get",
    filters: []
};