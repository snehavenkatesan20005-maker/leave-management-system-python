import sqlite3

def create_db():
    conn = sqlite3.connect("leave.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS employees(
        id TEXT PRIMARY KEY,
        name TEXT,
        password TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS leaves(
        emp_id TEXT,
        days INTEGER,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()


def register_employee(emp_id, name, password):
    conn = sqlite3.connect("leave.db")
    cur = conn.cursor()

    cur.execute("INSERT INTO employees VALUES(?,?,?)",
                (emp_id, name, password))

    conn.commit()
    conn.close()


def apply_leave(emp_id, days):
    conn = sqlite3.connect("leave.db")
    cur = conn.cursor()

    cur.execute("INSERT INTO leaves VALUES(?,?,?)",
                (emp_id, days, "Pending"))

    conn.commit()
    conn.close()


def get_leaves():
    conn = sqlite3.connect("leave.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM leaves")

    data = cur.fetchall()

    conn.close()

    return data


def approve_leave(emp_id):
    conn = sqlite3.connect("leave.db")
    cur = conn.cursor()

    cur.execute("UPDATE leaves SET status='Approved' WHERE emp_id=?",
                (emp_id,))

    conn.commit()
    conn.close()