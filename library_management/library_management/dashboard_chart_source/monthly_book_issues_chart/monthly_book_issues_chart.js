frappe.provide("frappe.dashboards.chart_sources");

frappe.dashboards.chart_sources["Monthly Book Issues Chart"] = {
    method: "library_management.library_management.dashboard_chart_source.monthly_book_issues_chart.monthly_book_issues_chart.get",
    filters: []
};