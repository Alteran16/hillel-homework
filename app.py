from flask import Flask, render_template

app = Flask(__name__)

products = [
  {"name": "Car", "category": "transport", "price": 10.99, "quantity": 100},
  {"name": "Little bear", "category": "soft toy", "price": 15.49, "quantity": 50},
  {"name": "Robot", "category": "toy", "price": 7.99, "quantity": 200}
]

customers = [
    {"name": "Vasya", "email": "vasya@example.com"},
    {"name": "Petya", "email": "petya@gmail.com"},
    {"name": "Masha", "email": "masha@yahoo.com"}
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/products")
def products_list():
    return render_template("items.html", products=products)

@app.route("/customers")
def customers_list():
    return render_template("customers.html", customers=customers)

if __name__ == "__main__":
    app.run(debug=True)