
import frappe


def book_created(doc, method=None):

    frappe.logger("library_management").info(
        f"New book created: {doc.name}"
    )
