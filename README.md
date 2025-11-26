A simple, clean, multi-page Tkinter application for user registration, login, and user listing with search functionality.
The app uses SQLite (app.db) for data storage and includes separate screens for login, registration, and viewing all users.

1) 📁 Project Structure

        ├── main.py          # Main entry point of the application
        ├── screen.py        # All UI screens (Login, Register, User List)
        ├── db.py            # Database connection + CRUD functions
        ├── view_user.py     # Standalone script to view database users in the terminal
        ├── app.db           # Auto-created SQLite database

2) ✨ Features

        🔐 Login Screen
        --> Login using email + password
        --> Validation message for success or failure
        --> Navigation to Register screen and User List screen

        📝 Register Screen
        --> Create a new user
        --> Validates minimum input
        --> Checks for duplicate email

        👥 Users List Screen
        --> Displays all registered users in a table
        --> Search users by name or email
        --> "Show All" button to refresh full list
        --> Back navigation button

        🗄️ Database Layer (SQLite)
        --> Creates users table automatically
        --> Add user
        --> Login verification
        --> Fetch all users
        --> Search users

        🖥️ view_user.py
        --> A standalone utility to view database contents from terminal.

3) 🚀 Getting Started

        - install python.
        - Run app using bash 'python main.py'.
        - View stored users (optional) 'python view_user.py'

4) 📦 Dependencies

        - tkinter
        - sqlite3
        - os (used in view_user.py)
