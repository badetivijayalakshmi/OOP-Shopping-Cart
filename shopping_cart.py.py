from abc import ABC,abstractmethod
class Product(ABC):
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
    @abstractmethod
    def show_details(self):
        pass

    def update_stock(self, qty):
        self.quantity += qty

class Electronics(Product):#Inherits from Product
    def __init__(self, name, price, quantity, brand, warranty):
        super().__init__(name, price, quantity) #Initializes the base class
        self.brand = brand
        self.warranty = warranty
    
    def show_details(self):#Overrides the abstract method
        print(f"Electronics: {self.brand} {self.name}, Price: Rs.{self.price}, Quantity: {self.quantity}, Warranty: {self.warranty} years")

class Stationery(Product):#Inherits from Product
    def __init__(self, name, price, quantity, category):
        super().__init__(name, price, quantity)
        self.category = category
    def show_details(self):#Overrides the abstract method
        print(f"Stationery: {self.name} ({self.category}), Price: Rs.{self.price}, Quantity: {self.quantity}")

class Customer:
    def __init__(self, name, email):
        self.__name = name
        self.__email = email
        self.cart = []
    @property #Getter for name
    def name(self):
        return self.__name
    @name.setter #Setter for name
    def name(self, new_name):
        self.__name = new_name
    @property #Getter for email
    def email(self):
        return self.__email 
    @email.setter #Setter for email
    def email(self, new_email):
        self.__email = new_email
    def add_to_cart(self, product, qty):
        if product.quantity >= qty:
            self.cart.append((product, qty))
            product.update_stock(-qty)
            print(f"Added {qty} of {product.name} to cart.")
        else:
            print(f"Insufficient stock for {product.name}.")
    def view_cart(self):
        print("Cart contents:")
        for item, qty in self.cart:
            print(f"{item.name}: {qty}")
    def checkout(self):
        total = sum(item.price * qty for item, qty in self.cart)
        print(f"Total amount for checkout: Rs.{total}")
        self.cart.clear()

def show_products(products):
    print("Available Products:")
    for i, product in enumerate(products, start=1):
        print(f"{i}. ", end="")
        product.show_details()

def main():
    products = [ 
        Electronics("Smartphone", 25000, 10, "Samsung", 2),
        Electronics("Laptop", 55000, 5, "CompWorld", 3),
        Stationery("Notebook", 50, 100, "Paper Goods"),
        Stationery("Pen", 20, 200, "Writing Instruments")
    ]
    customer = Customer("Alice", "alice22@example.com")

    while True:
        print("\n1. View Products\n2. Add to Cart\n3. View Cart\n4. Checkout\n5. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            show_products(products)
        elif choice == '2':
            show_products(products)
            try:
                idx = int(input("Enter product number to add to cart: ")) - 1
                qty = int(input("Enter quantity: "))
                if 0 <= idx < len(products):
                    customer.add_to_cart(products[idx], qty)         
                else:
                    print("Invalid product number.")
            except ValueError:
                print("Please enter valid numbers for product and quantity.")
        elif choice == '3':
            customer.view_cart()
        elif choice == '4':
            customer.checkout()
        elif choice == '5':
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()