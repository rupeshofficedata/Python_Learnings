# Aggregation = A relationship where one object contains another object. It is a "has-a" relationship. In aggregation, the contained object can exist independently of the container object.
# Composition = A relationship where one object is composed of another object. It is a "part-of" relationship. In composition, the contained object cannot exist independently of the container object.

# Class: blueprint for Library objects.
class Library:
    # Constructor: runs on instantiation, sets up this object's own instance attributes.
    def __init__(self, name):
        self.name = name
        self.books = []  # Composition: Library "has-a" list of Book objects.

    # Instance method: operates on this Library's own state (self.books).
    def add_book(self, book):
        self.books.append(book)

    def show_books(self):
        print(f"Books in {self.name} Library:")
        for book in self.books:
            # book's __str__ is called implicitly here (polymorphism: works for any Book).
            print(f"- {book}")

    def find_by_author(self, author):
        # Encapsulation: Library reads book.author directly, but relies on Book to
        # keep its own attributes consistent — it doesn't manage Book's internals.
        return [book for book in self.books if book.author == author] #syntax: list comprehension. 

        """ 
        result = []
        for book in self.books:
            if book.author == author:
                result.append(book)
        return result
        """

    def borrow_book(self, title):
        # Abstraction: Library doesn't know/care HOW borrowing works internally,
        # it just delegates to the Book object's own borrow() method.
        for book in self.books:
            if book.title == title:
                return book.borrow()
        print(f"'{title}' not found in {self.name} Library.")
        return False

    def available_books(self):
        return [book for book in self.books if book.is_available()]

# Class: blueprint for Book objects (the "part" in the Library's composition).
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False  # Encapsulation: internal state, changed only via methods below.

    # Behavior lives with the data it affects, instead of external code poking at is_borrowed directly.
    def borrow(self):
        if self.is_borrowed:
            print(f"'{self.title}' is already borrowed.")
            return False
        self.is_borrowed = True
        print(f"You borrowed '{self.title}'.")
        return True

    def return_book(self):
        self.is_borrowed = False
        print(f"'{self.title}' has been returned.")

    def is_available(self):
        return not self.is_borrowed

    # Dunder/magic method: lets Book define how it's converted to a string,
    # so print(book) / f"{book}" automatically use this instead of the default repr.
    def __str__(self):
        status = "borrowed" if self.is_borrowed else "available"
        return f"{self.title} by {self.author} ({status})"

# Example usage
# Object instantiation: each call below creates a distinct object (instance) from a class.
my_library = Library("City")
book1 = Book("1984", "George Orwell")
book2 = Book("To Kill a Mockingbird", "Harper Lee")
book3 = Book("Animal Farm", "George Orwell")
my_library.add_book(book1)
my_library.add_book(book2)
my_library.add_book(book3)

my_library.show_books()

print("\nBooks by George Orwell:")
for book in my_library.find_by_author("George Orwell"):
    print(f"- {book}")

print()
my_library.borrow_book("1984")
my_library.borrow_book("1984")  # already borrowed, behavior lives on Book

print("\nAvailable books:")
for book in my_library.available_books():
    print(f"- {book}")

# --- Same use case without composition, using plain dicts instead of Book objects ---
# Every operation that "belongs" to a book (borrow, availability check, display
# format) has to be reimplemented wherever it's needed, because there's no
# object to hang that behavior on.

library_dicts = {"name": "Town", "books": []}

def add_book_dict(library, title, author):
    print("inside add_book_dict")
    library["books"].append({"title": title, "author": author, "is_borrowed": False})

def borrow_book_dict(library, title):
    print("inside borrow_book_dict")
    for book in library["books"]:
        if book["title"] == title:
            if book["is_borrowed"]:
                print(f"'{title}' is already borrowed.")
                return False
            book["is_borrowed"] = True
            print(f"You borrowed '{title}'.")
            return True
    print(f"'{title}' not found in {library['name']} Library.")
    return False

add_book_dict(library_dicts, "Brave New World", "Aldous Huxley")
borrow_book_dict(library_dicts, "Brave New World")
# Any new place that needs "is this book available" or "borrow this book"
# has to duplicate the same dict-poking logic, and typos in key names
# ("titel", "is_borowed") fail silently instead of raising an error.