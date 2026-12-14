
frappe.provide("frappe.dashboards.chart_sources");

frappe.dashboards.chart_sources["Most Borrowed Books Chart"] = {
    method: "library_management.library_management.dashboard_chart_source.most_borrowed_books_chart.most_borrowed_books_chart.get",
    filters: []
};
