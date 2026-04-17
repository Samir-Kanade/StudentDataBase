import sqlite3

conn = sqlite3.connect("student.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT)")
conn.commit()
conn.close()

def add_student():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    id = int(input("Enter ID: "))
    name = input("Enter Name: ")
    cursor.execute("INSERT INTO students VALUES (?, ?)", (id, name))
    conn.commit()
    conn.close()
    print("Student Added")

def view_students():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    print("\nStudent List:")
    for i in data:
        print("ID:", i[0], "| Name:", i[1])
    conn.close()

def delete_student():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    id = int(input("Enter ID to delete: "))
    cursor.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    conn.close()
    print("Student Deleted")

while True:
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        add_student()
    elif choice == '2':
        view_students()
    elif choice == '3':
        delete_student()
    elif choice == '4':
        print("Program Ended")
        break
    else:
        print("Invalid Choice")