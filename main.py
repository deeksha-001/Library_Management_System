from create import add_member, add_book
from read import list_books, search_books, member_details
from update import update_member_email, update_book_stock
from delete import delete_member, delete_book
from borrow_book import borrow_book
from return_book import return_book
from reports import top_5_books, overdue_members, books_per_member

def menu():
    while True:
        print("\n📚 Online Library Management System")
        print("1. Add")
        print("2. Read")
        print("3. Update")
        print("4. Delete")
        print("5. Borrow Book")
        print("6. Return Book")
        print("7. Reports")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":  # Add
            print("Add:\n1. Member\n2. Book")
            sub = input("Select: ").strip()
            if sub == "1":
                name = input("Member Name: ")
                email = input("Member Email: ")
                print(add_member(name, email))
            elif sub == "2":
                title = input("Book Title: ")
                author = input("Author: ")
                category = input("Category: ")
                stock = int(input("Stock: "))
                print(add_book(title, author, category, stock))

        elif choice == "2":  # Read
            print("Read:\n1. List All Books\n2. Search Books\n3. Member Details")
            sub = input("Select: ").strip()
            if sub == "1":
                print(list_books())
            elif sub == "2":
                keyword = input("Enter search keyword: ")
                print(search_books(keyword))
            elif sub == "3":
                member_id = int(input("Enter Member ID: "))
                print(member_details(member_id))


        elif choice == "3":  # Update
            print("Update:\n1. Member Email\n2. Book Stock")
            sub = input("Select: ").strip()
            if sub == "1":
                member_id = int(input("Member ID: "))
                new_email = input("New Email: ")
                print(update_member_email(member_id, new_email))
            elif sub == "2":
                book_id = int(input("Book ID: "))
                new_stock = int(input("New Stock: "))
                print(update_book_stock(book_id, new_stock))

        elif choice == "4":  # Delete
            print("Delete:\n1. Member\n2. Book")
            sub = input("Select: ").strip()
            if sub == "1":
                member_id = int(input("Member ID: "))
                result = delete_member(member_id)
                print(result if result else "Cannot delete member; active borrowed books exist.")
            elif sub == "2":
                book_id = int(input("Book ID: "))
                result = delete_book(book_id)
                print(result if result else "Cannot delete book; currently borrowed.")

        elif choice == "5":  # Borrow
            member_id = int(input("Member ID: "))
            book_id = int(input("Book ID: "))
            print(borrow_book(member_id, book_id))

        elif choice == "6":  # Return
            record_id = int(input("Borrow Record ID: "))
            print(return_book(record_id))

        elif choice == "7":  # Reports
            print("Reports:\n1. Top 5 Most Borrowed Books\n2. Members with Overdue Books\n3. Total Books Borrowed Per Member")
            sub = input("Select: ").strip()
            if sub == "1":
                print(top_5_books())
            elif sub == "2":
                print(overdue_members())
            elif sub == "3":
                print(books_per_member())

        elif choice == "0":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    menu()