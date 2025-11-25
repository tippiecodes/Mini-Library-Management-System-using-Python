# Author : Tia Isabel Solanki
 # Admin No / Grp : 220892L / AA2303
allBooksDict = {}  #dictionary containing all books#


def validate_isbn(isbn_input):
    # Remove hyphens from the ISBN
    isbn_digits = ''.join(isbn_input.split('-'))

    # Check if the ISBN consists only of digits and has a length of 13
    if not isbn_digits.isdigit() or len(isbn_digits) != 13:
        print("Invalid ISBN number. Please enter a valid ISBN-13 number.")
        return False
    else:
        try:
            isbn = int(isbn_digits)  # Convert to integer if the ISBN is valid
            return True
        except ValueError:
            print("Invalid ISBN number. Please enter a valid ISBN-13 number.")
            return False


# adding a book #
def addbook(allBooksDict):
    while True:
        isbn_input = input("Enter the ISBN number of the book (or 'q' to return to the main menu): ")
        if isbn_input.lower() == 'q':
            break

        if isbn_input in allBooksDict:
            print("Book with this ISBN already exists in the library.")
            continue

        if not validate_isbn(isbn_input):  # Call validate_isbn with a string argument
            continue

        title = input("Enter the book title: ")
        print("Select the book type:")
        print("1. Hardcover")
        print("2. Paperback")
        print("3. Ebook")

        while True:
            booktype_choice = input("Enter the number corresponding to the book type: ")
            if booktype_choice.isdigit():
                booktype_choice = int(booktype_choice)
                if booktype_choice in [1, 2, 3]:
                    if booktype_choice == 1:
                        booktype = "hardcover"
                    elif booktype_choice == 2:
                        booktype = "paperback"
                    else:
                        booktype = "ebook"
                    break
                else:
                    print("Invalid choice. Please enter a valid number.")
            else:
                print("Invalid input. Please enter a valid number.")

        while True:
            quantity_input = input("Enter quantity of books: ")
            if quantity_input.isdigit():
                quantity = int(quantity_input)
                break
            else:
                print("Invalid input. Please enter a valid quantity.")

        allBooksDict[isbn_input] = [title, booktype, quantity]  # Use isbn_input here
        print("Book added successfully.")

        print(f"The book added is:\nISBN: {isbn_input}\nTitle: {title}\nType: {booktype}\nQuantity: {quantity}\n")

        anotherbook = input("Would you like to enter another book? (y/n)")
        if anotherbook.lower() == "n" or anotherbook.lower() == "no":
            return
        elif anotherbook.lower() == "y" or anotherbook.lower() == "yes":
            continue


def updatebook(allBooksDict):
    if not allBooksDict:
        print("-------------------------------------------------------------------------")
        print("There are no books in the library. Please add a book before updating.")
        print("-------------------------------------------------------------------------")
        return

    while True:
        isbn_input = input("Enter the ISBN number of the book you want to update (or 'q' to return to the main menu): ")

        if isbn_input.lower() == 'q':
            return

        if not validate_isbn(isbn_input):
            continue

        if isbn_input not in allBooksDict:
            print("Book with this ISBN does not exist in the library.")
            continue

        while True:
            update_options = input("What would you like to update?\n(1) ISBN\n(2) Title\n(3) Book Type\n(4) Quantity\n")
            if update_options.isdigit():
                update_options = int(update_options)
                if update_options in [1, 2, 3, 4]:
                    break
                else:
                    print("Invalid choice. Please enter a valid number.")
            else:
                print("Invalid input. Please enter a valid number.")

        if update_options == 1:
            new_isbn = input("Enter the new ISBN number: ")
            if not validate_isbn(new_isbn):
                print("Invalid ISBN number. Please enter a valid ISBN-13 number.")
            elif new_isbn in allBooksDict:
                print("Book with this ISBN already exists in the library.")
            else:
                allBooksDict[new_isbn] = allBooksDict.pop(isbn_input)
                isbn_input = new_isbn  # Update the ISBN input to the new ISBN
                print("ISBN number updated successfully.")

        elif update_options == 2:
            enter_title = input("Enter the updated title of the book: ")
            allBooksDict[isbn_input][0] = enter_title
            print("Book title updated successfully.")

        elif update_options == 3:
            while True:
                booktype_choice = input("Select the updated book type:\n(1) Hardcover\n(2) Paperback\n(3) Ebook\n")
                if booktype_choice.isdigit():
                    booktype_choice = int(booktype_choice)
                    if booktype_choice in [1, 2, 3]:
                        if booktype_choice == 1:
                            booktype = "hardcover"
                        elif booktype_choice == 2:
                            booktype = "paperback"
                        else:
                            booktype = "ebook"
                        allBooksDict[isbn_input][1] = booktype
                        print("Book type updated successfully.")
                        break
                    else:
                        print("Invalid choice. Please enter a valid number.")
                else:
                    print("Invalid input. Please enter a valid number.")
        elif update_options == 4:
            while True:
                enter_quantity = input("Enter the updated quantity of the book: ")
                if enter_quantity.isdigit():
                    allBooksDict[isbn_input][2] = int(enter_quantity)
                    print("Book quantity updated successfully.")
                    break
                else:
                    print("Invalid input. Please enter a valid quantity.")
        else:
            print("Invalid input. Please select a valid option.")

        updated_details = allBooksDict[isbn_input]
        print("Updated Book Details:")
        print(f"ISBN: {isbn_input}")
        print(f"Title: {updated_details[0]}")
        print(f"Type: {updated_details[1]}")
        print(f"Quantity Available: {updated_details[2]}")
        print("-" * 30)

        another_update = input("Would you like to update another book? (y/n)")
        if another_update.lower() == "n" or another_update.lower() == "no":
            break
        elif another_update.lower() != "y" and another_update.lower() != "yes":
            print("Invalid input. Please enter either 'y' or 'n'")


def viewbooks(allBooksDict):
    if not allBooksDict:
        print("---------------------------------------")
        print("No books available in the system.")
        print("---------------------------------------")
        return
    else:
        total_books = sum(book_info[2] for book_info in allBooksDict.values())
        print("------------------------------")
        print(f"Total number of books in the system: {total_books}")
        print("------------------------------")
        print("List of Books:")
        print("------------------------------")
        for isbn, book_info in allBooksDict.items():
            title, booktype, quantity = book_info
            print(f"ISBN: {isbn}")
            print(f"Title: {title}")
            print(f"Type: {booktype}")
            print(f"Quantity Available: {quantity}")
            print("-" * 30)

def removebook(allBooksDict):
    if not allBooksDict:
        print("---------------------------------------------------------")
        print("Cannot remove books as there are no books in the system.")
        print("---------------------------------------------------------")
        return

    while True:
        isbn_input = input("Enter the ISBN number of the book you want to remove (or 'q' to return to the main menu): ")
        if isbn_input.lower() == 'q':
            return

        if not validate_isbn(isbn_input):
            print("Invalid ISBN number. Please enter a valid ISBN-13 number.")
            continue

        if not isbn_input.isdigit():
            print("Invalid input. Please enter a valid ISBN number.")
            continue

        if isbn_input in allBooksDict:
            print(f"Removing book with ISBN: {isbn_input}")
            del allBooksDict[isbn_input]
            print("Book removed successfully.")
            total_books = sum(book_info[2] for book_info in allBooksDict.values())
            print(f"Total number of books in the system: {total_books}")
            break
        else:
            print("Book with this ISBN does not exist in the library. Please enter a valid ISBN.")
            continue
while True:
    #return to this menu#
    print("Welcome to the Mini Library Management System")
    print("How would you like to proceed?")
    print("(1)Add new book")
    print("(2)Update existing book")
    print("(3)Remove existing book")
    print("(4)View Books")
    print("(5)Exit")
    proceedNum = input("Enter a number to proceed: ")
    if proceedNum.lower() == 'q':
        break

    if not proceedNum.isdigit():
        print("Invalid input. Please enter a valid number.")
        continue

    proceedNum = int(proceedNum)

    if proceedNum == 1:
        addbook(allBooksDict)
    elif proceedNum == 2:
        updatebook(allBooksDict)
    elif proceedNum == 3:
        removebook(allBooksDict)
    elif proceedNum == 4:
         viewbooks(allBooksDict)
    elif proceedNum == 5:
        print("Thank You for using the Mini Library Management System. Please come again soon!")
        break
    else:
        print("Invalid number. Please choose a number from the options listed above.")




