import sqlite3

def login(emp_id, password):

    conn = sqlite3.connect("leave.db")
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM employees WHERE id=? AND password=?",
        (emp_id, password)
    )

    user = cur.fetchone()

    conn.close()

    return user