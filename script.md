Python & SQLite: Basic CRUD

A simple project to practice connecting Python with SQL using the built-in sqlite3 library. This script manages a user database through the terminal.
🚀 Key Learning Points

    Safe Connections: Using try...finally to ensure the database connection always closes, preventing file corruption.

    Security (SQL Injection): Using ? placeholders instead of f-strings to pass data safely into queries.

    Automatic Commits: Using with connection: to automatically save changes (commit) to the database.

    Batch Processing: Using executemany to insert multiple rows at once efficiently.

🛠️ How to Use

    Run the script:
    Bash

    python script.py

    Options:

        add: Insert a new user.

        search: List everyone in the database.

        update: Change a user's email.

        delete: Remove a user by ID.

        many: Test inserting a pre-defined list of users.

📂 Database Structure

The script creates a database.db file with a Users table:

    id: Unique ID (Auto-increment).

    name: User's name.

    age: User's age.

    email: Unique email address.

Created as part of my studies to become an data engineer.
#### thanks to Code with Josh: https://www.youtube.com/watch?v=tXJtY51xHq8

