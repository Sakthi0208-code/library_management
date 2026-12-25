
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


# Fixtures
fixtures = [
    # 1. Roles
    {
        "dt": "Role",
        "filters": [
            ["name", "in", ["Librarian", "Library Manager"]]
        ]
    },

    # 2. Custom Fields
    {
        "dt": "Custom Field",
        "filters": [
            ["dt", "in", ["Book Issue"]]
        ]
    },

    # 3. Custom Permissions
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

    # 4. Dashboard Chart Sources
    {
        "dt": "Dashboard Chart Source",
        "filters": [
            ["name", "in", [
                "Most Borrowed Books Chart",
                "Overdue Books by Member Chart",
                "Book Issue Status Chart",
                "Books by Category Chart",
                "Monthly Book Issues Chart"
            ]]
        ]
    },

    # 5. Dashboard Charts
    {
        "dt": "Dashboard Chart",
        "filters": [
            ["name", "in", [
                "Most Borrowed Books - Custom",
                "Overdue Books by Member - Custom",
                "Book Issue Status",
                "Books by Category",
                "Monthly Book Issues"
            ]]
        ]
    },

    # 6. Number Cards
    {
        "dt": "Number Card",
        "filters": [
            ["name", "in", [
                "Total Members",
                "Currently Issued",
                "Overdue Books",
                "Total Books"
            ]]
        ]
    },

    # 7. Query Reports
    {
        "dt": "Report",
        "filters": [
            ["name", "in", [
                "Member Report",
                "Overdue Books Report",
                "Book Issue Report",
                "Book Inventory Report"
            ]]
        ]
    },

    # 8. Workspace
    {
        "dt": "Workspace",
        "filters": [
            ["name", "=", "Library Management"]
        ]
    }
]


# Add to Apps Screen
add_to_apps_screen = [
    {
        "name": "library_management",
        "logo": "/assets/library_management/images/library.svg",
        "title": "Library Management",
        "route": "/desk/library_management/Workspaces/Library%20Management",
        "sequence_id": 30,
    }
]
