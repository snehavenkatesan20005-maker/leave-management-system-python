import database

def view_requests():

    data = database.get_leaves()

    for row in data:
        print("Employee:", row[0],
              "Days:", row[1],
              "Status:", row[2])


def approve(emp_id):

    database.approve_leave(emp_id)

    print("Leave approved")