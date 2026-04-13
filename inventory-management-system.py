def items_list(d):
    l = []
    for item in d.items():
        l.append(item)
    return l

def price_edit(d):
    n = input("Name of the item: ")
    if n in d:
        try:
            d[n][0] = float(input("New price: "))
            print("Price updated successfully!")
        except ValueError:
            print("Invalid price. Please enter a number.")
    else:
        print("Item not found.")

def remove_item(d):
    n = input("Name of the item: ")
    if n in d:
        del d[n]
        print(f"'{n}' removed successfully.")
    else:
        print("Item not found.")

def left(d):
    n = input("Name of the item: ")
    if n in d:
        return f"Quantity left for '{n}': {d[n][1]}"
    else:
        return "Item not found."

def discount(d):
    try:
        discount_percent = 1 - (float(input("Enter discount percentage: ")) / 100)
        for item, val in d.items():
            val[0] = round(val[0] * discount_percent, 2)
        print("Discount applied successfully!")
        all_items_with_price_and_quantity(d)
    except ValueError:
        print("Invalid discount value. Please enter a number.")

def add_item(d):
    n = input("Item name: ")
    if n not in d:
        try:
            price = float(input("Price: "))
            quantity = int(input("Quantity: "))
            d[n] = [price, quantity]
            print(f"'{n}' added successfully.")
        except ValueError:
            print("Invalid input. Price must be a number and quantity must be an integer.")
    else:
        print("Item already exists. Use 'Edit price' to modify it.")

def all_items_with_price_and_quantity(d):
    if not d:
        print("No items in inventory.")
    else:
        print("\n--- Inventory ---")
        for item, val in d.items():
            print(f"{item} -> Price: {val[0]}, Quantity: {val[1]}")

def item_search(d):
    n = input("What item are you interested in: ")
    if n in d:
        return f"{n}\n  Price: {d[n][0]}\n  Quantity: {d[n][1]}"
    return "Item not found."

def filter_item(d):
    try:
        mini = float(input("Minimum price: "))
        maxi = float(input("Maximum price: "))
        if mini > maxi:
            print("Minimum price cannot be greater than maximum price.")
            return {}
        d_filtered = {}
        for item, val in d.items():
            if mini <= val[0] <= maxi:
                d_filtered[item] = [val[0], val[1]]
        if not d_filtered:
            print("No items found in that price range.")
        return d_filtered
    except ValueError:
        print("Invalid input. Please enter numbers for price range.")
        return {}

def total_value(d):
    total = 0
    for item, val in d.items():
        total += val[0] * val[1]
    print(f"Total inventory value: {round(total, 2)}")

def check_low_stock(d, threshold=5):
    low = []
    for item, val in d.items():
        if val[1] <= threshold:
            low.append((item, val[1]))
    if low:
        print("\n⚠ Low stock warning:")
        for item, qty in low:
            print(f"  {item} -> only {qty} left")

def menu():
    print("\n--- MENU ---")
    print("1.  Show all items")
    print("2.  Add item")
    print("3.  Remove item")
    print("4.  Edit price")
    print("5.  Search item")
    print("6.  Apply discount")
    print("7.  Filter by price")
    print("8.  Check quantity left")
    print("9.  Total inventory value")
    print("10. Check low stock")
    print("11. Exit")

d = {}
print("Enter your initial inventory. Press Enter with no name to stop.\n")
while True:
    item = input("Item name (or press Enter to stop): ")
    if item == "":
        break
    try:
        price = float(input("Price: "))
        quantity = int(input("Quantity: "))
        d[item] = [price, quantity]
        print(f"'{item}' added.\n")
    except ValueError:
        print("Invalid input. Skipping this item.\n")

while True:
    menu()
    check_low_stock(d)
    choice = input("\nChoose an option: ")

    if choice == "1":
        all_items_with_price_and_quantity(d)

    elif choice == "2":
        add_item(d)

    elif choice == "3":
        remove_item(d)

    elif choice == "4":
        price_edit(d)

    elif choice == "5":
        print(item_search(d))

    elif choice == "6":
        discount(d)

    elif choice == "7":
        result = filter_item(d)
        if result:
            print("\n--- Filtered Items ---")
            for item, val in result.items():
                print(f"{item} -> Price: {val[0]}, Quantity: {val[1]}")

    elif choice == "8":
        print(left(d))

    elif choice == "9":
        total_value(d)

    elif choice == "10":
        check_low_stock(d, threshold=5)

    elif choice == "11":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number from 1 to 11.")