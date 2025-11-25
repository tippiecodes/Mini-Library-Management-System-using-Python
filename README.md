# Mini Library Management System using Python

This Mini Library Management System provides a simple console-based solution for managing book records. It allows users to add, update, remove and view books while ensuring accurate data entry through validation and structured function design.

## System Overview

The program stores all book information in a dictionary where each ISBN acts as a unique key. Each record tracks the book title, book type and available quantity. The system uses user-defined functions to handle each major operation and returns to the main menu after every task, maintaining continuous program flow.

ISBN-13 validation prevents incorrect entries, duplicate ISBNs are blocked and error handling is used for scenarios where the system is empty or when invalid inputs are given. Menu navigation is managed through loops to keep the program running smoothly until the user chooses to exit.

## Core Functions

### Add Book
Users can add a new book by entering:
- ISBN (validated and checked for duplicates)
- Book title
- Book type (Hardcover, Paperback or eBook)
- Quantity

Invalid ISBNs or repeated ISBNs trigger corrective prompts.

### Update Book
Users may update:
- ISBN  
- Title  
- Book type  
- Quantity  

When updating ISBN, the system ensures the new value is valid and unique.

### Remove Book
Removes a book record based on the ISBN entered.  
If the system has no books or the ISBN is not found, feedback is provided.

### View Books
Displays all stored book records, showing ISBN, title, type and quantity.  
Also calculates and displays the total number of books in the system.  
If no books exist, an appropriate message appears.

## Data Structure

Books are stored using a dictionary format:

```python
allBooksDict = {
    "ISBN": [title, booktype, quantity]
}
```


## Program Flow

1. Display the main menu  
2. User selects an option to add, update, remove or view books  
3. The corresponding function executes and performs necessary validation  
4. The system returns to the main menu after each operation  
5. The program exits only when the user chooses the exit option  

This loop-driven design ensures continuous interaction without restarting the program.
