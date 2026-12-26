#LTF
#GiG

import sqlite3

#i dont like that when borrowing or returning a book u can only tell user they borrowed/returned such and such id, 
# instead of the title of the book
class LibraryDAL:

    def __init__(self, db_name='library.db'):
        self.connection = sqlite3.connect(db_name)
        self._create_table()

    def _create_table(self):
        
        cursor = self.connection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                available BOOLEAN NOT NULL DEFAULT 1
            )
        ''')
        self.connection.commit()

    def add_book(self, title, author):
        cursor = self.connection.cursor()
        cursor.execute('INSERT INTO books (title, author) VALUES (?,?)', (title, author))
        self.connection.commit()

    def get_all_books(self):
        cursor = self.connection.cursor()
        cursor.execute("SELECT id, title, author, available FROM books")
        return cursor.fetchall()
    
    def borrow_book(self, book_id):
        cursor = self.connection.cursor()
        cursor.execute('UPDATE books SET available = 0 where id = ? and available = 1', (book_id,))
        self.connection.commit()

    def return_book(self, book_id):
        cursor = self.connection.cursor()
        cursor.execute('UPDATE books SET available = 1 where id = ?', (book_id,))
        self.connection.commit()

    def close_connection(self):
        self.connection.close()


class LibraryBLL:

    def __init__(self, dal):
        self.dal = dal

    def add_book(self, title, author):

        if not title or not isinstance(title, str):
            raise ValueError('Title must be a real title')
        if not author or not isinstance(author, str):
            raise ValueError("Author must be a name")
        self.dal.add_book(title, author)

    def get_all_books(self):
        return self.dal.get_all_books()
    
    def borrow_book(self, book_id):
        if not book_id or not isinstance(book_id, int):
            raise ValueError("Book ID must be a number")
        self.dal.borrow_book(book_id)

    def return_book(self, book_id):
        if not book_id or not isinstance(book_id, int):
            raise ValueError('Book ID must be a number')
        self.dal.return_book(book_id)


class LibraryAPP:

    def __init__(self, bll):
        self.bll = bll

    def display_choices(self):
        print("\n\nWelcome to the library")
        print('\n1. Add a book')
        print('2. See all the books')
        print('3. Borrow a book')
        print('4. Return a book')
        print('5. Exit')
    
    def run(self):
        while True:
            self.display_choices()
            choice = str(input('Please make a selection: '))
            if choice == '1':
                self.add_book()
            elif choice == '2':
                self.get_all_books()
            elif choice == '3':
                self.borrow_book()
            elif choice == '4':
                self.return_book()
            elif choice == '5':
                print('Flip side fn')
                break
            else:
                print('Invalid input, try again')

    def add_book(self):
        title = input('Enter the title of the book you wish to add: ')
        author = input('Enter the author of the book you wish to add: ')
        try:
            self.bll.add_book(title, author)
            print(f'{title} by {author} is now in the library')
        except ValueError as e:
            print(f'Error: {e}')
        
    def get_all_books(self):
        print('Books:\n')
        for book in self.bll.get_all_books(): print(f'{book}\n')
    
    def borrow_book(self):
        book_id = int(input('Please enter the ID of the book to be borrowed: '))
        try:
            self.bll.borrow_book(book_id)
            print(f'You borrowed book ID number {book_id}')
        except ValueError as e:
            print(f'Error: {e}')
        
    def return_book(self):
        book_id = int(input('Please enter the ID of the book to be returned: '))
        try:
            self.bll.return_book(book_id)
            print(f"You returned book ID number {book_id}")
        except ValueError as e:
            print(f'Error: {e}')
        
if __name__ == '__main__':
    dal = LibraryDAL()
    bll = LibraryBLL(dal)
    app = LibraryAPP(bll)
    app.run()