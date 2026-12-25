frappe.query_reports["Fine Payment History"] = {
    filters: [
        {
            fieldname: "member",
            label: __("Member"),
            fieldtype: "Link",
            options: "Member"
        },
        {
            fieldname: "book_issue",
            label: __("Book Issue"),
            fieldtype: "Link",
            options: "Book Issue"
        },
        {
            fieldname: "payment_mode",
            label: __("Payment Mode"),
            fieldtype: "Data"
        },
        {
            fieldname: "from_date",
            label: __("From Date"),
            fieldtype: "Date"
        },
        {
            fieldname: "to_date",
            label: __("To Date"),
            fieldtype: "Date"
        }
    ]
};