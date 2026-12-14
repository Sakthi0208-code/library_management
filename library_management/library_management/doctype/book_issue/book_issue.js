
frappe.ui.form.on("Book Issue", {

    refresh(frm) {

        // Show Return Book button for submitted active issues
        if (
            frm.doc.docstatus === 1 &&
            ["Issued", "Overdue"].includes(frm.doc.issue_status)
        ) {

            frm.add_custom_button(
                __("Return Book"),
                function () {

                    frappe.confirm(
                        "Are you sure you want to return this book?",

                        function () {

                            frm.call("return_book").then(() => {

                                frappe.show_alert({
                                    message: "Book returned successfully!",
                                    indicator: "green"
                                });

                                frm.reload_doc();

                            });

                        }
                    );

                }
            );
        }
    }
});
