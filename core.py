import csv

STATUSES = ("active", "inactive")

class RegisterError(Exception):
    """A problem the user can fix: bad input or a missing record."""

def add_record(conn,name,category):
    name, category = name.strip(), category.strip()
    if not name or not category:
        raise RegisterError("name and category cannot be empty")
    
    with conn:
        write = conn.execute(
            "INSERT INTO records (name,category) VALUES (?,?)",
            (name,category),
        )
    return write.lastrowid

def delete(conn,id):
    with conn:
        cur = conn.execute("DELETE FROM records WHERE id = ?", (id,))
    if cur.rowcount == 0:
        raise RegisterError(f"no record with id {id}")

def delete_all(conn):
    with conn:
        cur = conn.execute("DELETE FROM records")
    return cur.rowcount

def set_status(conn,id,status):
    if status not in STATUSES:
        raise RegisterError(f"status must be one of: {', '.join(STATUSES)}")
    with conn:
        cur = conn.execute("UPDATE records SET status = ? WHERE id = ?", (status, id))
    if cur.rowcount == 0:
        raise RegisterError(f"no record with id {id}")

def list_records(conn, status=None, category=None, query=None):
    sql = "SELECT * FROM records WHERE 1=1"
    params = []
    if status:
        sql += " AND status = ?"
        params.append(status)
    if category:
        sql += " AND category = ?"
        params.append(category)
    if query:
        sql += " AND name LIKE ?"
        params.append(f"%{query}%")
    sql += " ORDER BY id"
    return conn.execute(sql, params).fetchall()

def export_csv(rows, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "name", "category", "status", "create_at"])
        for r in rows:
            writer.writerow([r["id"], r["name"], r["category"], r["status"], r["create_at"]])
