from flask import Flask, render_template, abort

app = Flask(__name__)


# ---------- Класи (взяті з WH4.py) ----------

class Product:
    def __init__(self, name, category, price, quantity):
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity


class Customer:
    def __init__(self, name, email):
        self.name = name
        self.email = email


# ---------- Завантаження даних з файлу ----------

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


# Дані завантажуємо один раз при старті додатку
products, customers = load_from_file("shop_data.txt")


# ---------- Маршрути ----------

@app.route("/")
def index():
    return render_template(
        "index.html",
        products_count=len(products),
        customers_count=len(customers),
    )


@app.route("/products")
def products_list():
    return render_template("products.html", products=products)


@app.route("/products/<name>")
def product_detail(name):
    product = next((p for p in products if p.name == name), None)
    if product is None:
        abort(404)
    return render_template("product_detail.html", product=product)


@app.route("/customers")
def customers_list():
    return render_template("customers.html", customers=customers)


if __name__ == "__main__":
    app.run(debug=True)
