INSERT INTO users (username) VALUES ('alice');
INSERT INTO users (username) VALUES ('bob');
INSERT INTO users (username) VALUES ('charlie');

INSERT INTO roles (role_name) VALUES ('admin');
INSERT INTO roles (role_name) VALUES ('editor');
INSERT INTO roles (role_name) VALUES ('viewer');

INSERT INTO permissions (permission_name) VALUES ('read');
INSERT INTO permissions (permission_name) VALUES ('write');
INSERT INTO permissions (permission_name) VALUES ('delete');

INSERT INTO resources (resource_name) VALUES ('file1');
INSERT INTO resources (resource_name) VALUES ('file2');

INSERT INTO user_roles (user_id, role_id)
SELECT u.user_id, r.role_id FROM users u, roles r
WHERE (u.username = 'alice' AND r.role_name = 'admin')
   OR (u.username = 'bob' AND r.role_name = 'editor')
   OR (u.username = 'charlie' AND r.role_name = 'viewer');

INSERT INTO role_permissions (role_id, permission_id, resource_id)
SELECT r.role_id, p.permission_id, res.resource_id
FROM roles r, permissions p, resources res
WHERE 
    (r.role_name = 'admin' AND p.permission_name IN ('read', 'write', 'delete') AND res.resource_name IN ('file1', 'file2')) OR
    (r.role_name = 'editor' AND p.permission_name IN ('read', 'write') AND res.resource_name = 'file1') OR
    (r.role_name = 'viewer' AND p.permission_name = 'read' AND res.resource_name = 'file1');
