import mysql.connector


def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="school1"
    )


def add_student():
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    class_name = input("Enter Class: ")
    marks = float(input("Enter Marks: "))

    db = connect_db()
    cur = db.cursor()
    sql = "INSERT INTO students (name, age, class, marks) VALUES (%s, %s, %s, %s)"
    cur.execute(sql, (name, age, class_name, marks))
    db.commit()
    print("\n✔ Student added successfully!\n")


def update_student():
    student_id = int(input("Enter Student ID to Update: "))

    print("\nWhat do you want to update?")
    print("1. Name\n2. Age\n3. Class\n4. Marks")
    ch = int(input("Choose option: "))

    fields = {1: "name", 2: "age", 3: "class", 4: "marks"}
    field = fields.get(ch)

    if not field:
        print("Invalid choice!")
        return

    new_value = input(f"Enter new {field}: ")

    db = connect_db()
    cur = db.cursor()
    sql = f"UPDATE students SET {field} = %s WHERE id = %s"
    cur.execute(sql, (new_value, student_id))
    db.commit()

    print("\n✔ Student updated successfully!\n")


def delete_student():
    student_id = int(input("Enter Student ID to Delete: "))

    db = connect_db()
    cur = db.cursor()
    sql = "DELETE FROM students WHERE id = %s"
    cur.execute(sql, (student_id,))
    db.commit()

    print("\n✔ Student deleted successfully!\n")


def view_students():
    db = connect_db()
    cur = db.cursor()
    cur.execute("SELECT * FROM students")

    print("\n------ ALL STUDENTS ------")
    for row in cur.fetchall():
        print(row)
    print()

def search_student():
    print("\nSearch by:")
    print("1. Name")
    print("2. ID")
    choice = int(input("Choose option: "))

    db = connect_db()
    cur = db.cursor()

    if choice == 1:
        name = input("Enter name: ")
        sql = "SELECT * FROM students WHERE name LIKE %s"
        cur.execute(sql, ("%"+name+"%",))
    elif choice == 2:
        student_id = int(input("Enter ID: "))
        sql = "SELECT * FROM students WHERE id = %s"
        cur.execute(sql, (student_id,))
    else:
        print("Invalid choice")
        return

    print("\n------ SEARCH RESULTS ------")
    for row in cur.fetchall():
        print(row)
    print()


def main():
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. View All Students")
        print("5. Search Student")
        print("6. Exit")

        choice = int(input("Enter choice: "))

        if choice == 1:
            add_student()
        elif choice == 2:
            update_student()
        elif choice == 3:
            delete_student()
        elif choice == 4:
            view_students()
        elif choice == 5:
            search_student()
        elif choice == 6:
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Try again.\n")


if __name__ == "__main__":
    main()
