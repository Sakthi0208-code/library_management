
frappe.query_reports["Fine and Payment Overview"] = {
    filters: [
        {
            fieldname: "member",
            label: __("Member"),
            fieldtype: "Link",
            options: "Member"
        },
        {
            fieldname: "payment_status",
            label: __("Payment Status"),
            fieldtype: "Select",
            options: "\nNot Applicable\nUnpaid\nPartially Paid\nPaid"
        },
        {
            fieldname: "from_date",
            label: __("Return Date From"),
            fieldtype: "Date"
        },
        {
            fieldname: "to_date",
            label: __("Return Date To"),
            fieldtype: "Date"
        }
    ]
};
