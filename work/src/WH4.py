class Product:
    def __init__(self, name, category, price, quantity):
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity
    
    def change_price(self, new_price):
        self.price = new_price
    
    def change_quantity(self, new_quantity):
        self.quantity = new_quantity

class Customer:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.orders = []

    def add_order(self, order):
        self.orders.append(order)

class Order:
    def __init__(self):
        self.products = []
        self.total_price = 0

    def add_product(self, product):
        self.products.append(product)

    def calculate_total_price(self):
        self.total_price = sum(product.price for product in self.products)

def load_from_file(filename):
    products = []
    customers = []
    with open(filename, "r", encoding="utf-8") as file:
        current_section = None

        for line in file:
            line = line.strip()

            if line == "PRODUCTS":
                current_section = "PRODUCTS"
            elif line == "CUSTOMERS":
                current_section = "CUSTOMERS"
            elif line and current_section == "PRODUCTS":
                name, category, price, quantity = line.split(",")
                products.append(Product(name, category, float(price), int(quantity)))
            elif line and current_section == "CUSTOMERS":
                name, email = line.split(",")
                customers.append(Customer(name, email))

    return products, customers

products, customers = load_from_file("data/shop_data.txt")

for product in products:
    print(f"Product: {product.name}, Category: {product.category}, Price: {product.price}, Quantity: {product.quantity}")

for customer in customers:
    print(f"Customer: {customer.name}, Email: {customer.email}")