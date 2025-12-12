class Restaurant:
    def __init__(self, name):
        self.name = name
        self.menu = {
            "Burger": 5.99,
            "Pizza": 8.99,
            "Salad": 4.99,
            "Soda": 1.99  
        }
    def show_menu(self):
        print(f"Menu for {self.name}:")
        for item, price in self.menu.items():
            print(f"{item}: ₹{price:.2f}")
    
    def print_bill(self, orders):
        total = 0.0
        print("\nBill Details:")
        for item in orders:
            clean_item = item.title()
            if clean_item in self.menu:
                price = self.menu[clean_item]
                total += price
                print(f"{clean_item}: ${price:.2f}")
            else:
                print(f"{clean_item}: Item not found on menu.")
        print("------------------------------------------")
        print(f"Total Amount: ${total:.2f}")

cafe = Restaurant("Tech Cafe")
cafe.show_menu()

customer_orders = []
print("\nEnter your orders one by one. Type 'done' when finished:")

while True:
    choice = input("Order item: ").strip()
    if choice.lower() == 'done':
        break
    customer_orders.append(choice)
cafe.print_bill(customer_orders)