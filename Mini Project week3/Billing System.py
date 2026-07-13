class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def subtotal(self):
        return self.price * self.quantity


class Bill:
    def __init__(self, tax_rate=0.05):  # 5% tax by default
        self.products = []
        self.tax_rate = tax_rate

    def add_product(self, product):
        self.products.append(product)

    def calculate_total(self):
        subtotal = sum(p.subtotal() for p in self.products)
        tax = subtotal * self.tax_rate
        total = subtotal + tax
        return subtotal, tax, total

    def display_bill(self):
        print("\n===== Final Bill =====")
        print("{:<15} {:<10} {:<10} {:<10}".format("Product", "Price", "Qty", "Subtotal"))
        print("-" * 50)
        for p in self.products:
            print("{:<15} {:<10} {:<10} {:<10}".format(
                p.name, p.price, p.quantity, p.subtotal()
            ))
        subtotal, tax, total = self.calculate_total()
        print("-" * 50)
        print(f"Subtotal: {subtotal}")
        print(f"Tax (5%): {tax}")
        print(f"Total: {total}")
        print("======================\n")


# Interactive usage
bill = Bill(tax_rate=0.05)

while True:
    name = input("Enter product name (or 'done' to finish): ")
    if name.lower() == "done":
        break
    try:
        price = float(input("Enter price: "))
        quantity = int(input("Enter quantity: "))
        bill.add_product(Product(name, price, quantity))
    except ValueError:
        print("⚠️ Invalid input! Price must be a number, quantity must be an integer.")

bill.display_bill()
