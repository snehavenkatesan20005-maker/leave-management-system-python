import employee
import admin
import database

database.create_db()
print("Database Created Successfully")

while True:

    print("\nEMPLOYEE LEAVE MANAGEMENT SYSTEM")
    print("1. Apply Leave")
    print("2. View Leave Status")
    print("3. Admin Panel")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        employee.apply_leave()

    elif choice == "2":
        employee.view_leave_status()

    elif choice == "3":

        print("\nADMIN PANEL")
        print("1. View Leave Requests")
        print("2. Approve Leave")

        admin_choice = input("Enter choice: ")

        if admin_choice == "1":
            admin.view_requests()

        elif admin_choice == "2":
            admin.approve_leave()

    elif choice == "4":
        break