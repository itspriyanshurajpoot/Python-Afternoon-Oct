class Book:
    def __init__(self, title, price, author, copies):
        self.title = title
        self.price = price
        self.author = author
        self.copies = copies

    def __str__(self):
        return f"Title is {self.title}, Price is {self.price}, Author is {self.author} and Available copies is {self.copies}"



class Library:
    def __init__(self):
        self.list_of_books = []

    def add_book(self, new_book):
        for book in self.list_of_books:
            if book.title == new_book.title:
                book.copies += new_book.copies
                break
        else:
            self.list_of_books.append(new_book)

    def displayBook(self):
        for book in self.list_of_books:
            print(book)

    def search_book(self, title):
        for book in self.list_of_books:
            if book.title == title:
                print(book)
                break
        else:
            print("Book not found...")


class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.borrow_books = []

    def borrow(self, new_book, library):
        for book in self.borrow_books:
            if book.title == new_book.title:
                print("Already borrowed...")
                break
        else:
            self.borrow_books.append(new_book)
            for book in library.list_of_books:
                if book.title == new_book.title:
                    book.copies -= 1
            print("Borrowed successfully...")


    def return_book(self, new_book, library):
        for book in self.borrow_books:
            if book.title == new_book.title:
                self.borrow_books.remove(book)
                print("Return successfully...")
                for book in library.list_of_books:
                    if book.title == new_book.title:
                        book.copies += 1
                break
        else:
            print("You didn't borrowed that book...")


class Student(User):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def limit(self):
        return 2

    def borrow(self, new_book, library):
        if len(self.borrow_books) < self.limit():
            super().borrow(new_book, library)
        else:
            print("Limit reached...")


class Teacher(User):
    def __init__(self, name, age, teacher_id):
        super().__init__(name, age)
        self.teacher_id = teacher_id

    def limit(self):
        return 5

    def borrow(self, new_book, library):
        if len(self.borrow_books) < self.limit():
            super().borrow(new_book, library)
        else:
            print("Limit reached...")