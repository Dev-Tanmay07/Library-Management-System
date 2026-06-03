import csv
from datetime import datetime, timedelta

books = []
students = []
issued_books = []

def dashboard():
    print("\n=== DASHBOARD ===")
    print("Total Books:", len(books))
    print("Total Students:", len(students))
    print("Issued Books:", len(issued_books))

def add_book():
    book = {
        "id": int(input("Book ID: ")),
        "name": input("Book Name: "),
        "author": input("Author: "),
        "category": input("Category: "),
        "copies": int(input("Copies: "))
    }
    books.append(book)
    print("Book added.")

def add_student():
    student = {
        "id": int(input("Student ID: ")),
        "name": input("Student Name: ")
    }
    students.append(student)
    print("Student added.")

def search_book():
    key = input("Enter Book ID or Name: ").lower()
    for book in books:
        if str(book["id"]) == key or key in book["name"].lower():
            print(book)

def issue_book():
    book_id = int(input("Book ID: "))
    student_id = int(input("Student ID: "))

    for book in books:
        if book["id"] == book_id and book["copies"] > 0:
            issue_date = datetime.now()
            due_date = issue_date + timedelta(days=14)

            issued_books.append({
                "book_id": book_id,
                "student_id": student_id,
                "issue_date": issue_date.strftime("%Y-%m-%d"),
                "due_date": due_date.strftime("%Y-%m-%d")
            })

            book["copies"] -= 1
            print("Book issued.")
            return

def return_book():
    book_id = int(input("Book ID: "))
    student_id = int(input("Student ID: "))

    for record in issued_books:
        if record["book_id"] == book_id and record["student_id"] == student_id:
            due = datetime.strptime(record["due_date"], "%Y-%m-%d")
            late_days = (datetime.now() - due).days
            fine = max(0, late_days * 5)

            issued_books.remove(record)

            for book in books:
                if book["id"] == book_id:
                    book["copies"] += 1

            print("Book returned.")
            print("Fine: ₹", fine)
            return

while True:
    print("\\n1 Dashboard")
    print("2 Add Book")
    print("3 Add Student")
    print("4 Search Book")
    print("5 Issue Book")
    print("6 Return Book")
    print("7 Exit")

    choice = input("Choice: ")

    if choice == "1":
        dashboard()
    elif choice == "2":
        add_book()
    elif choice == "3":
        add_student()
    elif choice == "4":
        search_book()
    elif choice == "5":
        issue_book()
    elif choice == "6":
        return_book()
    elif choice == "7":
        break
