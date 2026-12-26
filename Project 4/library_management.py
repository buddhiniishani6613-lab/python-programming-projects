books = []

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add a Book")
    print("2. View All Books")
    print("3. Search a Book")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        book = input("Enter Book Name: ")
        books.append(book)
        print("Book Added Successfully!")

    elif choice == 2:
        if not books:
            print("No Books Available")
        else:
            print("\n----- BOOK LIST -----")
            for book in books:
                print(book)

    elif choice == 3:
        search_book = input("Enter Book Name to Search: ")

        if search_book in books:
            print("Book Found")
        else:
            print("Book Not Found")

    elif choice == 4:
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid Choice! Please try again.")
