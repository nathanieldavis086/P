#LTF
#GiG
import sqlite3

class LibraryDAL:

    def __init__(self, db_name='lib.db'):
        self.connection = sqlite3.connect(db_name)
        self._create_books_table()
        self._create_users_table()

    def _create_books_table(self):
        cursor = self.connection.cursor()

        cursor.execute(
            '''CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT UNIQUE NOT NULL,
                author TEXT NOT NULL,
                genre TEXT NOT NULL,
                available BOOLEAN NOT NULL DEFAULT 1
            )''' )
        self.connection.commit()
    
    def _create_users_table(self):
        cursor = self.connection.cursor()

        cursor.execute(
            '''CREATE TABLE IF NOT EXISTS users (
            username TEXT UNIQUE NOT NULL,
            books_borrowed INTEGER NOT NULL CHECK(books_borrowed < 4)
            )'''
        )

    def login(self, username):
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?,', (username,))
        if cursor.fetchone is None:
            raise ValueError("Username doesn't exist")
    
    def add_book(self, title, author, genre):
        cursor = self.connection.cursor()
        if isinstance(title, (int, float)):
            title = str(title)
        cursor.execute('INSERT INTO books (title, author, genre) VALUES (?,?,?)', (title, author, genre))
        self.connection.commit()

    def add_user(self, username, books_borrowed=0):
        try:
            cursor = self.connection.cursor()
            cursor.execute('INSERT INTO users (username, books_borrowed) VALUES (?,?)', (username, books_borrowed))
            self.connection.commit()
        except Exception as e:
            self.connection.rollback()
            print(f'Error: {e}')

    def get_all_books(self):
        cursor = self.connection.cursor()
        cursor.execute('SELECT id, title, author, genre, available FROM books')
        return cursor.fetchall()

    def borrow_book(self, username, book_id=None, title=None):
        cursor = self.connection.cursor()
        cursor.execute('SELECT books_borrowed FROM users WHERE username = ?', (username,))
        result = cursor.fetchone()
        if not result:
            raise ValueError("User doesn't exist")
        books_borrowed = result[0]
        if books_borrowed > 3:
            raise ValueError('You can borrow three books maximum')
        try:
            if book_id:
                cursor.execute('SELECT * FROM books WHERE id = ? AND available = 1', (book_id,))
                if cursor.fetchone() is None:
                    raise ValueError("Book not available or doesn't exist")
                cursor.execute('UPDATE books SET available = 0 WHERE id = ? AND available = 1', (book_id,))
            elif title:
                cursor.execute('SELECT * FROM books WHERE title = ? AND available = 1', (title,))
                if cursor.fetchone() is None:
                    raise ValueError("Book not available or doesn't exist")
                cursor.execute('UPDATE books SET available = 0 where title = ? and available = 1', (title,))
            cursor.execute('UPDATE users SET books_borrowed = books_borrowed + 1 WHERE username = ?', (username,))
            self.connection.commit()
        except Exception as e:
            self.connection.rollback()
            print(f'Error: {e}')

    def return_book(self, username, book_id=None, title=None):
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        result = cursor.fetchone()
        if not result:
            raise ValueError("User doesn't exist")
        
        try:
            if book_id:
                cursor.execute('SELECT * FROM books WHERE id = ? AND available = 0', (book_id,))
                if cursor.fetchone() is None:
                    raise ValueError("Book wasn't borrowed or doesn't exist")
                cursor.execute('UPDATE books SET available = 1 WHERE id = ? AND available = 0', (book_id,))
            elif title:
                cursor.execute('SELECT * FROM books WHERE title = ? AND available = 0', (title,))
                if cursor.fetchone() is None:
                    raise ValueError("Book not available or doesn't exist")
                cursor.execute('UPDATE books SET available = 1 where title = ? and available = 0', (title,))
            cursor.execute('UPDATE users SET books_borrowed = books_borrowed - 1 WHERE username = ?', (username,))
            self.connection.commit()
        except Exception as e:
            self.connection.rollback()
            print(f'Error: {e}')

    def remove_book(self, book_id):
        cursor = self.connection.cursor()
        cursor.execute('DELETE FROM books WHERE id = ?', (book_id,))
        self.connection.commit()

    def __del__(self):
        self.connection.close()


class LibraryBLL:

    def __init__(self, dal):
        self.dal = dal

    def login(self, username):
        if username is None:
            raise ValueError("Must enter a username")
        try:
            self.dal.login(username)
            return True
        except ValueError as e:
            print(f"Error: {e}")
            return False

    def add_book(self, title, author, genre):

        if not title or not isinstance(title, (str, int, float)):
            raise ValueError('Title must be a title')
        if not author or not isinstance(author, str):
            raise ValueError('Author must be an author')
        if not genre or not isinstance(genre, str):
            raise ValueError('Genre must be a genre')
        self.dal.add_book(title, author, genre)
    
    def add_user(self, username, books_borrowed=0):

        if not username or len(username) < 8 or not any(char.isalpha() for char in username):
            raise ValueError("Username must have letters and be 8 or more characters")
        self.dal.add_user(username, books_borrowed)

    def get_all_books(self):
        books = self.dal.get_all_books()
        if not books:
            return "No books found"
        return books
    
    def borrow_book(self, username, book_id=None, title=None):

        if not username or not isinstance(username, str):
            raise ValueError("Must enter a username")
        
        if book_id or title:
            try:
                self.dal.borrow_book(username, book_id, title)
                return True
            except:
                raise ValueError("Must enter either title or book ID")

    def return_book(self, username, book_id=None, title=None):
        if not username or not isinstance(username, str):
            raise ValueError("Must enter a username")
        
        if book_id or title:
            try:
                self.dal.return_book(username, book_id, title)
                return True
            except:
                raise ValueError("Must enter either title or book ID")
            
    def remove_book(self, book_id):
        if book_id is None or not isinstance(book_id, int):
            raise ValueError("Must enter a book ID to remove")
        try:
            self.dal.remove_book(book_id)
            return True  # Indicate success
        except ValueError as e:
            print(f"Error: {e}")
            return False    #indicate failure
        
    
class LibraryAPP:

    def __init__(self, bll):
        self.bll = bll

    def login(self):
        username = input("\n\nDear user, welcome to the library. I'm glad you could join us.\nPlease, enter your username to continue:   ")
        try:
            self.bll.login(username)
            return True
        except ValueError as e:
            print(f"Error: {e}")
            return False
        
    def add_book(self):
        title = input("Enter the title of the book to be added:  ")
        author = input("Enter the author:  ")
        genre = input("Enter the genre:  ")
        self.bll.add_book(title, author, genre)
    
    def add_user(self):
        print("Be advised, dear user, that all new users are assigned to have borrowed 0 books by default\n")
        username = input("Please, enter a user name with *at least* 8 characters and 1 letter:  ")
        books_borrowed = None
        self.bll.add_user(username, books_borrowed)

    def get_all_books(self):
        self.bll.get_all_books()

    #for these next two u could prohibit some character as book id and title, then have it be the key to bypassing input
    #but methinks true intuition is impossible within the bounds of bool
    #but im gonna give it a try and a half
    def borrow_book(self):
        username = input("Please, enter your user name:  ")
        print("Be advised, dear user, that you must enter one of book ID or title.\nPress enter to bypass the other if you wish")
        book_id = input("Enter the departing book's ID(Press enter to bypass):  ")
        title = input("Enter the departing book's title(Press enter to bypass):  ")
        self.bll.borrow_book(username, book_id, title)

    def return_book(self):
        username = input("Please, enter your user name:  ")
        print("Be advised, dear user, that you must enter one of book ID or title.\nPress enter to bypass the other if you wish")
        book_id = input("Enter the returning book's ID(Press enter to bypass):  ")
        title = input("Enter the returning book's title(Press enter to bypass):  ")
        self.bll.borrow_book(username, book_id, title)

    def remove_book(self):
        print("For this one, dear user, you must have the book's ID")
        book_id = input("Please, enter the ID of the book to be removed:  ")
        self.bll.remove_book(book_id)

    def run(self):
        while not self.login():
            pass
        while True:
                self.display_choices()
                choice = input("Enter your choice:  ")
                if choice == 1:
                    continue#Finish

    def display_choices(self):
        print("1. See all books in the library")
        print("2. Add a book")
        print("3. Add a user")
        print("4. Borrow a book")
        print("5. Return a book")
        print("6. Remove a book")
        print("7. Quit")

    def 