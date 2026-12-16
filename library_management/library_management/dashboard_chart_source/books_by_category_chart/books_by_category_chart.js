frappe.provide("frappe.dashboards.chart_sources");

frappe.dashboards.chart_sources["Books by Category Chart"] = {
    method: "library_management.library_management.dashboard_chart_source.books_by_category_chart.books_by_category_chart.get",
    filters: []
};