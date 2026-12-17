
# LIBRARY MANAGEMENT SYSTEM

import sqlite3


# DATABASE CONNECTION
def create_database():
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id TEXT PRIMARY KEY,
            name TEXT,
            author TEXT,
            status TEXT DEFAULT 'Available'
        )
    """)

    conn.commit()
    conn.close()

    print("Database Created Successfully!")


# ADD BOOK
def add_book():
    print("\n--- ADD BOOK ---")

    book_id = input("Enter Book ID: ")
    book_name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO books (id, name, author, status) VALUES (?, ?, ?, ?)",
            (book_id, book_name, author, "Available")
        )

        conn.commit()
        print("Book Added Successfully!")

    except sqlite3.IntegrityError:
        print("Book ID Already Exists!")

    conn.close()


# VIEW BOOKS
def view_books():
    print("\n--- VIEW BOOKS ---")

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")
    records = cursor.fetchall()

    conn.close()

    if len(records) == 0:
        print("No Books Available")

    else:
        for book in records:
            print("\nBook ID:", book[0])
            print("Book Name:", book[1])
            print("Author:", book[2])
            print("Status:", book[3])


# SEARCH BOOK
def search_book():
    print("\n--- SEARCH BOOK ---")

    book_id = input("Enter Book ID to Search: ")

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
    book = cursor.fetchone()

    conn.close()

    if book:
        print("\nBook Found!")
        print("Book ID:", book[0])
        print("Book Name:", book[1])
        print("Author:", book[2])
        print("Status:", book[3])

    else:
        print("Book Not Found!")


# ISSUE BOOK
def issue_book():
    print("\n--- ISSUE BOOK ---")

    book_id = input("Enter Book ID to Issue: ")

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
    book = cursor.fetchone()

    if book is None:
        print("Book Not Found!")

    elif book[3] == "Issued":
        print("Book Already Issued!")

    else:
        cursor.execute(
            "UPDATE books SET status = 'Issued' WHERE id = ?",
            (book_id,)
        )
        conn.commit()
        print("Book Issued Successfully!")

    conn.close()


# RETURN BOOK
def return_book():
    print("\n--- RETURN BOOK ---")

    book_id = input("Enter Book ID to Return: ")

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
    book = cursor.fetchone()

    if book is None:
        print("Book Not Found!")

    elif book[3] == "Available":
        print("Book Is Already Available!")

    else:
        cursor.execute(
            "UPDATE books SET status = 'Available' WHERE id = ?",
            (book_id,)
        )
        conn.commit()
        print("Book Returned Successfully!")

    conn.close()


# MAIN MENU
def main():

    while True:

        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Add Book")
        print("2. View Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_book()

        elif choice == "2":
            view_books()

        elif choice == "3":
            search_book()

        elif choice == "4":
            issue_book()

        elif choice == "5":
            return_book()

        elif choice == "6":
            print("\nThank You!")
            break

        else:
            print("Invalid Choice!")


# PROGRAM START
create_database()
main()
