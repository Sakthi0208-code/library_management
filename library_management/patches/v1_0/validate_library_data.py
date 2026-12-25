
import frappe


def execute():
    errors = []

    # 1. Validate Book records
    books = frappe.get_all(
        "Book",
        fields=["name", "total_copies", "available_copies"]
    )

    for book in books:
        total = book.total_copies
        available = book.available_copies

        if total is None or available is None:
            errors.append(
                f"Book {book.name}: Copy count is missing."
            )
            continue

        if total < 0 or available < 0:
            errors.append(
                f"Book {book.name}: Copy counts cannot be negative."
            )

        if available > total:
            errors.append(
                f"Book {book.name}: Available copies exceed total copies."
            )

    # 2. Validate Member records
    members = frappe.get_all(
        "Member",
        fields=["name", "member_name", "email", "status"]
    )

    for member in members:
        if not member.member_name:
            errors.append(
                f"Member {member.name}: Member name is missing."
            )

        if not member.email:
            errors.append(
                f"Member {member.name}: Email is missing."
            )

        if member.status not in ["Active", "Inactive"]:
            errors.append(
                f"Member {member.name}: Invalid membership status."
            )

    # 3. Collect valid Book and Member IDs
    valid_books = set(
        frappe.get_all("Book", pluck="name")
    )

    valid_members = set(
        frappe.get_all("Member", pluck="name")
    )

    # 4. Validate Book Issue records
    issues = frappe.get_all(
        "Book Issue",
        fields=[
            "name",
            "book",
            "member",
            "issue_status"
        ]
    )

    valid_statuses = ["Issued", "Returned", "Overdue"]

    for issue in issues:
        if issue.issue_status not in valid_statuses:
            errors.append(
                f"Book Issue {issue.name}: Invalid issue status."
            )

        if not issue.book or issue.book not in valid_books:
            errors.append(
                f"Book Issue {issue.name}: Linked Book does not exist."
            )

        if not issue.member or issue.member not in valid_members:
            errors.append(
                f"Book Issue {issue.name}: Linked Member does not exist."
            )

    # 5. Report validation results
    if errors:
        message = "\n".join(errors)

        frappe.log_error(
            message=message,
            title="Library Management Data Validation Failed"
        )

        frappe.throw(
            f"Library data validation failed:\n{message}"
        )

    frappe.logger("library_management").info(
        "Library Management validation completed successfully. "
        f"Books: {len(books)}, "
        f"Members: {len(members)}, "
        f"Book Issues: {len(issues)}."
    )
