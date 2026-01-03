import sqlite3
import os

DB_PATH = 'rbac.db'

def initialize_db(conn):
    print("→ [INIT] Loading schema...")
    with open('rbac_schema.sql', 'r') as f:
        conn.executescript(f.read())
    print("→ [INIT] Loading sample data...")
    with open('rbac_data.sql', 'r') as f:
        conn.executescript(f.read())
    conn.commit()
    print("→ [INIT] Initialization complete.")

def query_access(conn):
    sql = """
    SELECT u.username, r.role_name, p.permission_name, res.resource_name
    FROM users u
    JOIN user_roles ur ON u.user_id = ur.user_id
    JOIN roles r ON ur.role_id = r.role_id
    JOIN role_permissions rp ON r.role_id = rp.role_id
    JOIN permissions p ON rp.permission_id = p.permission_id
    JOIN resources res ON rp.resource_id = res.resource_id
    ORDER BY u.username, r.role_name, res.resource_name, p.permission_name;
    """
    cursor = conn.execute(sql)
    rows = cursor.fetchall()
    print("\n🔐 Current Access List:")
    for row in rows:
        print(f"User: {row[0]}, Role: {row[1]}, Permission: {row[2]}, Resource: {row[3]}")

def check_user_permission(conn, username, permission, resource):
    sql = """
    SELECT 1
    FROM users u
    JOIN user_roles ur ON u.user_id = ur.user_id
    JOIN role_permissions rp ON ur.role_id = rp.role_id
    JOIN permissions p ON rp.permission_id = p.permission_id
    JOIN resources res ON rp.resource_id = res.resource_id
    WHERE u.username = ?
      AND p.permission_name = ?
      AND res.resource_name = ?
    LIMIT 1;
    """
    cursor = conn.execute(sql, (username, permission, resource))
    result = cursor.fetchone()
    if result:
        print(f"[✔] '{username}' HAS '{permission}' access on '{resource}'")
    else:
        print(f"[✖] '{username}' does NOT have '{permission}' access on '{resource}'")

def main():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)

    initialize_db(conn)
    query_access(conn)

    print()
    check_user_permission(conn, 'alice', 'delete', 'file1')
    check_user_permission(conn, 'bob', 'delete', 'file1')
    check_user_permission(conn, 'charlie', 'read', 'file1')

    conn.close()

if __name__ == '__main__':
    main()
