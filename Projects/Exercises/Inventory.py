#LTF
#GiG

import sqlite3

class InventoryDAL:
    def __init__(self, db_name="inventory.db"):
        """
        Initializes the database connection and creates the products table if it doesn't exist.
        """
        self.connection = sqlite3.connect(db_name)
        self._create_table()

    def _create_table(self):
        """
        Creates the products table to store product data if it doesn't already exist.
        """
        cursor = self.connection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                price REAL NOT NULL CHECK(price > 0),
                quantity INTEGER NOT NULL CHECK(quantity >= 0)
            )
        ''')
        self.connection.commit()

    def add_product(self, name, price, quantity):
        """
        Adds a new product to the inventory.
        """
        cursor = self.connection.cursor()
        cursor.execute("INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)", (name, price, quantity))
        self.connection.commit()
        

    def get_all_products(self):
        """
        Retrieves all products from the inventory.
        """
        cursor = self.connection.cursor()
        cursor.execute("SELECT id, name, price, quantity FROM products")
        return cursor.fetchall()

    def update_product(self, product_id, name=None, price=None, quantity=None):
        """
        Updates details of a specific product.
        """
        cursor = self.connection.cursor()
        if name:
            cursor.execute("UPDATE products SET name = ? WHERE id = ?", (name, product_id))
        if price:
            cursor.execute("UPDATE products SET price = ? WHERE id = ?", (price, product_id))
        if quantity is not None:
            cursor.execute("UPDATE products SET quantity = ? WHERE id = ?", (quantity, product_id))
        self.connection.commit()

    def delete_product(self, product_id):
        """
        Deletes a product from the inventory based on its ID.
        """
        cursor = self.connection.cursor()
        cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
        self.connection.commit()

    def close_connection(self):
        """
        Closes the database connection.
        """
        self.connection.close()


class InventoryBLL:

    def __init__(self, dal):
        self.dal = dal

    def add_product(self, name, price, quantity):
        if not name or not isinstance(name, str):
            raise ValueError("Name must be a name")
        if not isinstance(price, (int, float)) or price <= 0:
            raise ValueError('Price must be a positive number')
        if not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Quantity must be a number")
        self.dal.add_product(name, price, quantity)

    def update_product(self, product_id, name=None, price=None, quantity=None):
        if not isinstance(product_id, int) or product_id <= 0:
            raise ValueError("Product ID must be valid")
        if name is not None and not isinstance(name, str):
            raise ValueError('Enter a proper name')
        if price is not None and not isinstance(price, (int, float)) or price <= 0:
            raise ValueError("Price must be positive")
        if quantity is not None and not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Quantity must be an integer")
        self.dal.update_product(product_id, name, price, quantity)

    def get_all_products(self):
        return self.dal.get_all_products()

    def delete_product(self, product_id):
        if not isinstance(product_id, int) or product_id <= 0:
            raise ValueError("Product ID must be valid")
        self.dal.delete_product(product_id)


class InventoryService:

    def __init__(self, bll):
        self.bll = bll

    def add_product(self, name, price, quantity):
        if not name or not isinstance(name, str):
            raise ValueError('Name must be a name')
        if not isinstance(price, (int, float)) or price <= 0:
            raise ValueError('Price must be a positive number')
        if not isinstance(quantity, int) or quantity < 0:
            raise ValueError('Quantity must be a number')
        
        return f'{quantity} of {name} added at {price}'
    
    def get_all_products(self):
        products = self.bll.get_all_products()
        if not products:
            return "No products to display"
        
        return [
           str(
            {
                'ID': product[0],
                'Name': product[1],
                'Price': f'${product[2]:.2f}',
                'Quantity': product[3]
            })
            for product in products
        ]
    
    def update_product(self, product_id, name=None, price=None, quantity=None):
        if not isinstance(product_id, int) or product_id <= 0:
            raise ValueError('Product ID must be valid')
        
        if name and price and quantity is None:
            raise ValueError('You must provide at least one out of name, price, and quantity')
        self.bll.update_product(product_id, name, price, quantity)
        return f'Product ID #{product_id} has been updated'

    def delete_product(self, product_id):
        if not isinstance(product_id, int) or product_id <= 0:
            raise ValueError('Product ID must be valid')
        self.bll.delete_product(product_id)
        return f'Product ID {product_id} has been deleted'
    
class InventoryApp:

    def __init__(self, service):
        self.service = service

    def display_menu(self):
        print('\nWelcome to Inventory')
        print('1. Add product')
        print('2. Update product')
        print('3. See all products')
        print('4. Delete product')
        print('5. Exit')

    def add_product(self):
        name = input("Enter the product name: ").strip()
        price = input('Enter the product price: ').strip()
        quantity = input('Enter the product quantity: ').strip()

        try:
            price = float(price)
            quantity = int(quantity)
            result = self.service.add_product(name, price, quantity)
            print(result)
        except ValueError as e:
            print(f'Error: {e}')

    def get_all_products(self):
        products = self.service.get_all_products()
        if isinstance(products, str):
            print(products)
        else:
            print('\nCurrent inventory:')
            print(products)
        
    def update_product(self):
        product_id = input('Enter ID of the product to update: ').strip()
        name = input('Enter name of product to update: ').strip()
        price = input('Enter price of product to update: ').strip()
        quantity = input('Enter quantity of product to update: ').strip()

        try:
            product_id = int(product_id)
            price = float(price) if price else None
            quantity = int(quantity) if quantity else None
            result = self.service.update_product(product_id, name, price, quantity)
            print(result)
        except ValueError as e:
            print(f'Error: {e}')
        
    def delete_product(self):
        product_id = input('Enter ID of the product to delete: ').strip()
        try:
            product_id = int(product_id)
            result = self.service.delete_product(product_id)
            print(result)
        except ValueError as e:
            print(f'Error: {e}')
        
    def run(self):
        while True:
            self.display_menu()
            choice = input('Make your choice: ').strip()
            if choice == '1':
                self.add_product()
            elif choice == '2':
                self.update_product()
            elif choice == '3':
                self.get_all_products()
            elif choice == '4':
                self.delete_product()
            elif choice == '5':
                print('Flip side fn')
                break
            else:
                print('Invalid choice, try again')


if __name__ == "__main__":
    dal = InventoryDAL()
    bll = InventoryBLL(dal)
    service = InventoryService(bll)
    app = InventoryApp(service)
    app.run()