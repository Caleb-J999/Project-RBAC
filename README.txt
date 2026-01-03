# Role-Based Access Control (RBAC) Simulation

## Overview
This project simulates a Role-Based Access Control system using SQLite and Python. It demonstrates how users, roles, permissions, and resources can be managed and queried to enforce access control.

## Features
- **Database schema** with tables for users, roles, permissions, resources, and their relationships.
- Sample data insertion for users, roles, permissions, and resource mappings.
- Python script to initialize the database, run queries, and check user permissions.
- Example queries showing:
  - Who has access to what.
  - Permission checks for specific users.
  
## Files

- `rbac.py`: Python script to initialize the SQLite database, run access queries, and check permissions.
- `rbac_schema.sql`: SQL schema defining the tables and their relationships.
- `rbac_data.sql`: SQL script inserting sample users, roles, permissions, resources, and their mappings.
- `README.md`: Project documentation.

## Setup and Usage

1. **Prerequisites:**
   - Python 3.x installed
   - No additional Python packages are required (uses built-in `sqlite3`)

2. **Running the project:**
   - Extract the project files into a folder.
   - Open a terminal in the folder.
   - Run the command:
     ```bash
     python rbac.py
     ```
   - The script will:
     - Create and initialize the SQLite database (`rbac.db`).
     - Populate the database with sample data.
     - Display current access rights.
     - Demonstrate permission checks for example users.
