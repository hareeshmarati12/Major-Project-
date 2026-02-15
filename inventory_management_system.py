
class Product:
    def __init__(self, product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    def __repr__(self):
        return f"ID: {self.product_id}, Name: {self.name}, Price: ₹{self.price}, Qty: {self.quantity}"


class Inventory:
    def __init__(self):
        # Dictionary (Hash Map) for fast lookup O(1)
        self.products = {}

    # Add product
    def add_product(self, product_id, name, price, quantity):
        if product_id in self.products:
            print("Product already exists! Updating quantity.")
            self.products[product_id].quantity += quantity
        else:
            self.products[product_id] = Product(product_id, name, price, quantity)
        print("Product added successfully.")

    # Remove product
    def remove_product(self, product_id):
        if product_id in self.products:
            del self.products[product_id]
            print("Product removed.")
        else:
            print("Product not found.")

    # Search product
    def search_product(self, product_id):
        return self.products.get(product_id, "Product not found.")

    # Update stock
    def update_stock(self, product_id, quantity):
        if product_id in self.products:
            self.products[product_id].quantity = quantity
            print("Stock updated.")
        else:
            print("Product not found.")

    # Display inventory
    def display_inventory(self):
        if not self.products:
            print("Inventory empty.")
        else:
            for product in self.products.values():
                print(product)

    # Sort by price
    def sort_by_price(self):
        sorted_products = sorted(self.products.values(), key=lambda x: x.price)
        for product in sorted_products:
            print(product)

    # Low stock alert
    def low_stock_alert(self, threshold):
        print("Low Stock Items:")
        for product in self.products.values():
            if product.quantity < threshold:
                print(product)


# -------------------------
# Driver Code
# -------------------------
if __name__ == "__main__":
    inventory = Inventory()

    inventory.add_product(101, "Laptop", 55000, 10)
    inventory.add_product(102, "Mouse", 500, 50)
    inventory.add_product(103, "Keyboard", 1500, 5)

    print("\nAll Products:")
    inventory.display_inventory()

    print("\nSearch Product 102:")
    print(inventory.search_product(102))

    print("\nSorted by Price:")
    inventory.sort_by_price()

    print("\nLow Stock (threshold 10):")
    inventory.low_stock_alert(10)
