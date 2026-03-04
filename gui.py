import tkinter as tk
import database
import login

database.create_db()

def register():

    emp_id = id_entry.get()
    name = name_entry.get()
    password = pass_entry.get()

    database.register_employee(emp_id, name, password)

    result.config(text="Employee Registered")


def login_user():

    emp_id = id_entry.get()
    password = pass_entry.get()

    user = login.login(emp_id, password)

    if user:
        result.config(text="Login Successful")
    else:
        result.config(text="Invalid Login")


def apply_leave():

    emp_id = id_entry.get()
    days = days_entry.get()

    database.apply_leave(emp_id, days)

    result.config(text="Leave Applied")


def view_leaves():

    data = database.get_leaves()

    text_box.delete("1.0", tk.END)

    for row in data:
        text_box.insert(tk.END,
                        f"{row[0]}  {row[1]} days  {row[2]}\n")


window = tk.Tk()
window.title("Leave Management System")
window.geometry("400x500")

tk.Label(window, text="Employee ID").pack()
id_entry = tk.Entry(window)
id_entry.pack()

tk.Label(window, text="Name").pack()
name_entry = tk.Entry(window)
name_entry.pack()

tk.Label(window, text="Password").pack()
pass_entry = tk.Entry(window, show="*")
pass_entry.pack()

tk.Button(window, text="Register", command=register).pack(pady=5)
tk.Button(window, text="Login", command=login_user).pack(pady=5)

tk.Label(window, text="Leave Days").pack()
days_entry = tk.Entry(window)
days_entry.pack()

tk.Button(window, text="Apply Leave", command=apply_leave).pack(pady=5)
tk.Button(window, text="View Leaves", command=view_leaves).pack(pady=5)

result = tk.Label(window, text="")
result.pack()

text_box = tk.Text(window, height=10, width=40)
text_box.pack()

window.mainloop()