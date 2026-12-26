#LTF
#GiG

class Book:

    def __init__(self, title, author, book_id):
        self.author = author
        self.title = title
        self.book_id = book_id
        self.is_borrowed = False

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f'ID: {self.book_id}\nAuthor: {self.author}\nTitle: {self.title}\nStatus: {status}'
    
class User:

    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book):
        if not book.is_borrowed:
            book.is_borrowed = True
            self.borrowed_books.append(book)
            return f"{self.name} has borrowed {book.title}."
        return f"{book.title} is already borrowed."
        
    def return_book(self, book):
        if book in self.borrowed_books:
            book.is_borrowed = False
            self.borrowed_books.remove(book)
            return f"{self.name} returned {book.title}"
        return f"{self.name} didn't borrow {book.title}"
        
    def __str__(self):
        return f"Name: {self.name}\nUser ID:{self.user_id}"
        
class Library:

    def __init__(self):
        self.users = {}
        self.books = {}

    def add_book(self, book_id, title, author):
        if book_id not in self.books:
            self.books[book_id] = Book(book_id, title, author)
            return f'{title} added to the library'
        return f'{title} is already in the library'

    def add_user(self, user_id, name):
        if user_id not in self.users:
            self.users[user_id] = User(user_id, name)
            return f'{name} is now a member'
        return f'User ID {user_id} is already a member'
    
    def borrow_book(self, user_id, book_id):
        user = self.users.get(user_id)
        book = self.books.get(book_id)

        if not user:
            return f'404 fn: User ID {user_id} not found'
        
        if not book:
            return f'Book ID {book_id} not found'
        
        return user.borrow_book(book)
    
    def list_books(self):
        return '\n'.join(str(book) for book in self.books.values())
    
    def __str__(self):
        return f'Library with {len(self.books)} books and {len(self.users)} members'
    
if __name__ == '__main__':
    library = Library()