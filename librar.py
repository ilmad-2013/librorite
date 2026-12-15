
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        if self.is_borrowed == False:
            self.is_borrowed = True
            print(self.title, "has been borrowed successfully.")
        else:
            print(self.title, "is already borrowed.")

    def return_book(self):
        if self.is_borrowed == True:
            self.is_borrowed = False
            print(self.title, "has been returned successfully.")
        else:
            print(self.title, "was not borrowed.")

    def __str__(self):
        if self.is_borrowed:
            status = "Borrowed"
        else:
            status = "Available"

        return f"Title: {self.title}, Author: {self.author}, Status: {status}"


# Creating book objects
book1 = Book("Things Fall Apart", "Chinua Achebe")
book2 = Book("Purple Hibiscus", "Chimamanda Adichie")

# Displaying books
print(book1)
print(book2)

print("\n--- Borrowing Books ---")
book1.borrow()

print("\n--- Returning Books ---")
book1.return_book()

# Displaying updated book information
print("\n--- Updated Library Records ---")
print(book1)
print(book2)
