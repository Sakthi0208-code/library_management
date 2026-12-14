
app_name = "library_management"
app_title = "Library_management"
app_publisher = "Sakthi"
app_description = "Library Management System for proper updation of books"
app_email = "sakthimahenthar23@gmail.com"
app_license = "mit"


# Document Events
doc_events = {
    "Book": {
        "after_insert": "library_management.events.book_created"
    }
}


# Scheduled Tasks
scheduler_events = {
    "daily": [
        "library_management.tasks.update_overdue_books"
    ]
}


fixtures = [
    {
        "dt": "Role",
        "filters": [
            ["name", "in", ["Librarian", "Library Manager"]]
        ]
    },
    {
        "dt": "Custom Field",
        "filters": [
            ["dt", "in", ["Book Issue"]]
        ]
    },
    {
        "dt": "Custom DocPerm",
        "filters": [
            ["parent", "in", [
                "Book",
                "Member",
                "Book Issue",
                "Dashboard Chart",
                "Dashboard Chart Source"
            ]]
        ]
    },
    {
        "dt": "Dashboard Chart",
        "filters": [
            ["name", "in", [
                "Most Borrowed Books - Custom",
                "Overdue Books by Member - Custom"
            ]]
        ]
    },
    {
        "dt": "Dashboard Chart Source",
        "filters": [
            ["name", "in", [
                "Most Borrowed Books Chart",
                "Overdue Books by Member Chart"
            ]]
        ]
    }
]
