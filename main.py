from datetime import datetime

#Inventory 
products = [
    ["Name:Laptop",   "Quantity:10", "Price:4000"],
    ["Name:Keyboard", "Quantity:11", "Price:50"],
    ["Name:Airpods",  "Quantity:5",  "Price:200"],
]

#Ledger
class Node:
    def __init__(self, action, product, detail):
        self.time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.action = action
        self.product = product
        self.detail = detail
        self.next = None

class Ledger:
    def __init__(self):
        self.head = None
        self.tail = None

    def add(self, action, product, detail):
        node = Node(action, product, detail)
        if self.head is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def show(self):
        if self.head is None:
            print("Empty ledger")
            return
        cur = self.head
        while cur:
            print(f"[{cur.time}] {cur.action} - {cur.product} - {cur.detail}")
            cur = cur.next

ledger = Ledger()

#Orders 
orders = []

#Product Functions 
def product_price(name):
    for product in products:
        product_name = product[0].split(":",1)[1]
        price_value = product[2].split(":",1)[1]
        if product_name.lower() == name.lower():
            return f"The price of {product_name} is ${price_value}."
    return "Product not found."

def add_product(Name, Quantity, Price):
    if Name.replace(" ","").isalpha() and Quantity.isdigit() and Price.isdigit():
        new_product = [f"Name:{Name}", f"Quantity:{Quantity}", f"Price:{Price}"]
        products.append(new_product)
        ledger.add("ADD", Name, f"Quantity:{Quantity}, Price:{Price}")
        print("Product added:", new_product)
    else:
        print("Invalid input. Use letters for name, numbers for quantity/price.")

def update_product(Name, Quantity, Price):
    for product in products:
        product_name = product[0].split(":",1)[1]
        if product_name.lower() == Name.lower():
            product[1] = f"Quantity:{Quantity}"
            product[2] = f"Price:{Price}"
            ledger.add("UPDATE", Name, f"Quantity:{Quantity}, Price:{Price}")
            print(" Product updated:", product)
            return
    print("Product not found.")

def display_products_fifo():
    print("\nProducts (FIFO - oldest first):")
    for product in products:
        print(", ".join(product))

def display_products_lifo():
    print("\nProducts (LIFO - newest first):")
    for product in reversed(products):
        print(", ".join(product))

def display_low_stock(threshold=5):
    print(f"\nProducts with quantity ≤ {threshold}:")
    found = False
    for product in products:
        qty = int(product[1].split(":",1)[1])
        if qty <= threshold:
            print(", ".join(product))
            found = True
    if not found:
        print("All products have sufficient stock.")

#User Ordering
def place_order():
    name = input("Enter product name to order: ").strip()
    qty = input("Enter quantity: ").strip()
    for product in products:
        product_name = product[0].split(":",1)[1]
        stock = int(product[1].split(":",1)[1])
        if product_name.lower() == name.lower():
            if qty.isdigit() and int(qty) <= stock:
                product[1] = f"Quantity:{stock - int(qty)}"
                order_detail = f"{qty} x {product_name}"
                orders.append(order_detail)
                ledger.add("ORDER", product_name, order_detail)
                print(f"Order placed: {order_detail}")
            else:
                print(f"Not enough stock. Available: {stock}")
            return
    print("Product not found.")

def display_orders(order_type="fifo"):
    if not orders:
        print("No orders placed yet.")
        return
    print("\nOrders placed by users:")
    if order_type == "fifo":
        for idx, order in enumerate(orders,1):
            print(f"{idx}. {order}")
    else:
        for idx, order in enumerate(reversed(orders),1):
            print(f"{idx}. {order}")

def remove_product(Name):
    for idx, product in enumerate(products):
        product_name = product[0].split(":", 1)[1]
        if product_name.lower() == Name.lower():
            removed_product = products.pop(idx)
            ledger.add("REMOVE", Name, f"Removed product: {removed_product}")
            print(f"✅ Product removed: {removed_product}")
            return
    print("Product not found.")

# Main Menu 
while True:
    print("\nSelect role:")
    print("a = Admin")
    print("u = User")
    print("q = Quit")
    role = input("Enter choice: ").strip().lower()

    if role == "q":
        print("Exiting program.")
        break

    elif role == "a":
        while True:
            print("\nAdmin Menu:")
            print("d = Display products")
            print("p = Product price")
            print("a = Add product")
            print("u = Update product")
            print("r = Remove product")
            print("l = Display ledger")
            print("b = Low stock items")
            print("o = See orders")
            print("back = Go back to role selection")
            print("q = Quit")
            choice = input("Enter choice: ").strip().lower()

            if choice == "d":
                order = input("Display order — f = FIFO, l = LIFO: ").lower()
                if order == "l":
                    display_products_lifo()
                else:
                    display_products_fifo()
            elif choice == "p":
                name = input("Enter product name: ")
                print(product_price(name))
            elif choice == "a":
                Name = input("Name: ")
                Quantity = input("Quantity: ")
                Price = input("Price: ")
                add_product(Name, Quantity, Price)
            elif choice == "u":
                Name = input("Name: ")
                Quantity = input("Quantity: ")
                Price = input("Price: ")
                update_product(Name, Quantity, Price)
            elif choice == "r":
                Name = input("Enter product name to remove: ")
                remove_product(Name)
            elif choice == "l":
                ledger.show()
            elif choice == "b":
                display_low_stock()
            elif choice == "o":
                order_type = input("Display order type — f = FIFO, l = LIFO: ").lower()
                display_orders("l" if order_type=="l" else "fifo")
            elif choice == "back":
                break  
            elif choice == "q":
                exit()
            else:
                print("Invalid option.")

    elif role == "u":
        while True:
            print("\nUser Menu:")
            print("d = Display products")
            print("p = Product price")
            print("o = Place order")
            print("back = Go back to role selection")
            choice = input("Enter choice: ").strip().lower()

            if choice == "d":
                display_products_fifo()
            elif choice == "p":
                name = input("Enter product name: ")
                print(product_price(name))
            elif choice == "o":
                place_order()
            elif choice == "back":
                break  
            else:
                print("Invalid option.")

    else:
        print("Invalid role. Try again.")
