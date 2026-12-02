class OrderItem:
    def __init__(self, product, rate, quantity):
        self.product = product
        self.rate = rate
        self.quantity = quantity
        self.amount = rate * quantity

    def display(self):
        print("Product:", self.product)
        print("Rate:", self.rate)
        print("Quantity:", self.quantity)
        print("Amount:", self.amount)
        print("-" * 20)


class CafeManagementSystem:
    def __init__(self):
        self.products = {
            "Espresso": 120.0,
            "Cappuccino": 160.0,
            "Cold Coffee": 180.0,
            "Veg Sandwich": 140.0,
        }
        self.ordersList = []

    def display_menu(self):
        if not self.products:
            print("No products available in the cafe.")
            return

        print("\n--- Cafe Menu (Product & Rates) ---")
        for product, rate in self.products.items():
            print(f"{product}: ₹{rate}")
        print("-" * 20)

    def add_product(self, product, rate):
        self.products[product] = rate
        return True

    def place_order(self, product, quantity):
        if product not in self.products:
            print("Product", product, "not found in menu.")
            return False

        rate = self.products[product]
        order = OrderItem(product, rate, quantity)
        self.ordersList.append(order)
        return True

    def display_orders(self):
        if not self.ordersList:
            print("No orders placed yet.")
            return

        total_bill = 0
        for order in self.ordersList:
            order.display()
            total_bill += order.amount
        print("Total Bill:", total_bill)

    def find_order(self, product):
        found = False
        for order in self.ordersList:
            if order.product.lower() == product.lower():
                order.display()
                found = True
        if not found:
            print("No order found for product:", product)


def main():
    cms = CafeManagementSystem()

    while True:
        print("\n--- Cafe Management System ---")
        print("1. Display Menu (Product & Rates)")
        print("2. Add Product & Rate")
        print("3. Place Order")
        print("4. Display All Orders & Bill")
        print("5. Find Order by Product")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            cms.display_menu()

        elif choice == "2":
            product = input("Enter product name: ")
            rate = float(input("Enter rate: "))
            cms.add_product(product, rate)
            print("Product added/updated successfully!")

        elif choice == "3":
            cms.display_menu()
            product = input("Enter product name to order: ")
            quantity = int(input("Enter quantity: "))
            if cms.place_order(product, quantity):
                print("Order placed successfully!")

        elif choice == "4":
            print("\n--- Order Records ---")
            cms.display_orders()

        elif choice == "5":
            product = input("Enter product name to search: ")
            cms.find_order(product)

        elif choice == "6":
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1-6.")


if __name__ == "__main__":
    main()
    