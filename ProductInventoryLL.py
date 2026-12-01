class ProductNode:
    def __init__(self, product_id, name, quantity, price):
        self.product_id = product_id
        self.name = name
        self.quantity = quantity
        self.price = price
        self.next = None


class SupermarketInventory:
    def __init__(self):
        self.head = None

    # 1. Add a new product
    def add_product(self, product_id, name, quantity, price):
        # Prevent duplicate Product IDs
        temp = self.head
        while temp:
            if temp.product_id == product_id:
                print(f"Product ID {product_id} already exists.")
                return
            temp = temp.next

        new_node = ProductNode(product_id, name, quantity, price)
        if self.head is None:
            self.head = new_node
            return

        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    # 2. Search for a product using Product ID
    def search_product(self, product_id):
        temp = self.head
        while temp:
            if temp.product_id == product_id:
                print(
                    f"Found -> ID: {temp.product_id} | Name: {temp.name} | "
                    f"Qty: {temp.quantity} | Price: {temp.price}"
                )
                return temp
            temp = temp.next

        print(f"Product ID {product_id} not found.")
        return None

    # 3. Update product quantity
    def update_quantity(self, product_id, new_quantity):
        temp = self.head
        while temp:
            if temp.product_id == product_id:
                temp.quantity = new_quantity
                print(f"Updated quantity for '{temp.name}' (ID: {product_id}) to {new_quantity}.")
                return
            temp = temp.next

        print(f"Product ID {product_id} not found.")

    # 4. Delete a product that is discontinued
    def delete_product(self, product_id):
        temp = self.head
        prev = None

        if temp is None:
            print("Inventory is empty.")
            return

        if temp.product_id == product_id:
            self.head = temp.next
            print(f"Discontinued product '{temp.name}' (ID: {product_id}) deleted.")
            return

        while temp and temp.product_id != product_id:
            prev = temp
            temp = temp.next

        if temp is None:
            print(f"Product ID {product_id} not found.")
            return

        prev.next = temp.next
        print(f"Discontinued product '{temp.name}' (ID: {product_id}) deleted.")

    # 5. Display all products
    def display_all(self):
        if self.head is None:
            print("Inventory is empty.")
            return

        print("\n--- Supermarket Product Inventory ---")
        temp = self.head
        while temp:
            print(
                f"ID: {temp.product_id} | Name: {temp.name} | "
                f"Qty: {temp.quantity} | Price: {temp.price}"
            )
            temp = temp.next
        print("-------------------------------------\n")

    # 6. Find the product with the highest price
    def highest_priced_product(self):
        if self.head is None:
            print("Inventory is empty.")
            return

        max_node = self.head
        temp = self.head.next

        while temp:
            if temp.price > max_node.price:
                max_node = temp
            temp = temp.next

        print(
            f"Highest Priced Product -> ID: {max_node.product_id} | Name: {max_node.name} | "
            f"Qty: {max_node.quantity} | Price: {max_node.price}"
        )

    # 7. Display products whose quantity is below a specified limit
    def low_stock_products(self, limit):
        if self.head is None:
            print("Inventory is empty.")
            return

        print(f"\n--- Products with Quantity Below {limit} ---")
        temp = self.head
        found = False
        while temp:
            if temp.quantity < limit:
                print(
                    f"ID: {temp.product_id} | Name: {temp.name} | "
                    f"Qty: {temp.quantity} | Price: {temp.price}"
                )
                found = True
            temp = temp.next

        if not found:
            print("No products below the specified limit.")
        print("------------------------------------------\n")


# --- Example Usage ---
if __name__ == "__main__":
    store = SupermarketInventory()

    # 1. Add products
    store.add_product(101, "Basmati Rice 5kg", 25, 550.0)
    store.add_product(102, "Olive Oil 1L", 8, 920.0)
    store.add_product(103, "Whole Wheat Bread", 4, 45.0)
    store.add_product(104, "Almonds 500g", 15, 480.0)

    # 5. Display all
    store.display_all()

    # 2. Search
    store.search_product(102)

    # 3. Update quantity
    store.update_quantity(103, 20)

    # 6. Highest price
    store.highest_priced_product()

    # 7. Below quantity limit
    store.low_stock_products(18)

    # 4. Delete discontinued product
    store.delete_product(101)
    store.display_all()