from datetime import datetime



class Medicine:
    def __init__(self, med_id, name, price, stock, expiry):
        self.med_id = med_id
        self.name = name
        self.price = price
        self.stock = stock
        self.expiry = expiry

    def __str__(self):
        return f"{self.med_id} | {self.name} | ₹{self.price} | Stock: {self.stock} | Exp: {self.expiry}"


medicines = []

def get_positive_int(msg):
    while True:
        value=int(input(msg))
        if value>=0:
            return value
        print("Value cannot be negative")

def get_positive_float(msg):
    while True:
        value=float(input(msg))
        if value>=0.0:
            return value
        print("Value cannot be negative")

def get_valid_exp(): 
    while True: 
        expiry = input("Enter Expiry Date (DD-MM-YYYY): ")
        try: 
            exp_date = datetime.strptime(expiry, "%d-%m-%Y") 
            if exp_date.date() > datetime.today().date(): 
                return expiry 
            else:
                print("Expired medicines are not allowed") 
        except ValueError: print("Invalid date format")


def add_medicine():
    med_id = input("Enter Medicine ID: ").strip()
    name = input("Enter Medicine Name: ").strip()
    price_input = input("Enter Price: ").strip()
    stock_input = input("Enter Stock: ").strip()
    expiry = input("Enter Expiry Date (DD-MM-YYYY): ").strip()

    errors = []

    # Validate Medicine ID
    if not med_id:
        errors.append("Medicine ID cannot be empty")
    elif any(m.med_id == med_id for m in medicines):
        errors.append("Medicine ID already exists")

    # Validate Name
    if not name:
        errors.append("Medicine name cannot be empty")

    # Validate Price
    try:
        price = float(price_input)
        if price <= 0:
            errors.append("Price must be greater than 0")
    except ValueError:
        errors.append("Price must be a valid number")

    # Validate Stock
    try:
        stock = int(stock_input)
        if stock < 0:
            errors.append("Stock cannot be negative")
    except ValueError:
        errors.append("Stock must be a valid integer")

    # Validate Expiry Date
    try:
        exp_date = datetime.strptime(expiry, "%d-%m-%Y")
        if exp_date.date() <= datetime.today().date():
            errors.append("Expired medicines are not allowed")
    except ValueError:
        errors.append("Expiry date must be in DD-MM-YYYY format")

    # Show all errors together
    if errors:
        print("\nMedicine could not be added because:")
        for i, error in enumerate(errors, 1):
            print(f"{i}. {error}")
        return

    # Add medicine if everything is valid
    medicines.append(Medicine(med_id, name, price, stock, expiry))

    print("\nMedicine added successfully")


def view_medicines():
    if not medicines:
        print("No medicines available")
    else:
        print("\n------------- MEDICINES -------------")
        for med in medicines:
            print(med)


def search_medicine():
    med_id = input("Enter Medicine ID: ")

    for med in medicines:
        if med.med_id == med_id:
            print("Medicine found:")
            print(med)
            return

    print("Medicine not found")


def update_medicine():
    med_id = input("Enter Medicine ID to update: ")

    for med in medicines:
        if med.med_id == med_id:
            med.name = input("Enter New Name: ")
            med.price = get_positive_float(("Enter New Price: "))
            med.stock = get_positive_int(("Enter New Stock: "))
            med.expiry = get_valid_exp()

            print("Medicine updated successfully")
            return

    print("Medicine not found")


def delete_medicine():
    med_id = input("Enter Medicine ID to delete: ")

    for med in medicines:
        if med.med_id == med_id:
            medicines.remove(med)
            print("Medicine deleted successfully")
            return

    print("Medicine not found")


def restock_medicine():
    med_id = input("Enter Medicine ID: ")

    for med in medicines:
        if med.med_id == med_id:
            qty = get_positive_int(("Enter quantity to add: "))
            med.stock += qty
            print(f"Stock updated. New stock: {med.stock}")
            return

    print("Medicine not found")


def sell_medicine():
    med_id = input("Enter Medicine ID: ")

    for med in medicines:
        if med.med_id == med_id:
            qty = get_positive_int(("Enter quantity to sell: "))

            if qty <= med.stock:
                med.stock -= qty
                total = qty * med.price
                print(f"Sale successful. Total = ₹{total}")
                print(f"Remaining stock: {med.stock}")
            else:
                print("Insufficient stock")
            return

    print("Medicine not found")


def return_medicine():
    med_id = input("Enter Medicine ID: ")

    for med in medicines:
        if med.med_id == med_id:
            qty = get_positive_int(("Enter quantity returned: "))
            med.stock += qty
            refund = qty * med.price

            print(f"Medicine returned successfully")
            print(f"Refund Amount = ₹{refund}")
            return

    print("Medicine not found")


def generate_bill():
    total = 0

    print("\nEnter medicine IDs. Type 'done' to finish.")

    while True:
        med_id = input("Medicine ID: ")

        if med_id.lower() == "done":
            break

        found = False

        for med in medicines:
            if med.med_id == med_id:
                qty = get_positive_int(("Quantity: "))

                if qty <= med.stock:
                    amount = qty * med.price
                    med.stock -= qty
                    total += amount

                    print(f"{med.name} x {qty} = ₹{amount}")
                else:
                    print("Insufficient stock")

                found = True
                break

        if not found:
            print("Medicine not found")

    print(f"\nTotal Bill = ₹{total}")


def low_stock():
    print("\n------------- LOW STOCK -------------")
    found = False

    for med in medicines:
        if med.stock < 10:
            print(med)
            found = True

    if not found:
        print("No low stock medicines")


def out_of_stock():
    print("\n------------- OUT OF STOCK -------------")
    found = False

    for med in medicines:
        if med.stock == 0:
            print(med)
            found = True

    if not found:
        print("No out of stock medicines")


def inventory_value():
    total = 0

    for med in medicines:
        total += med.stock * med.price

    print(f"Total Inventory Value = ₹{total}")


def view_expired():
    print("\n------------- EXPIRED MEDICINES -------------")

    today = datetime.today()
    found = False

    for med in medicines:
        exp_date = datetime.strptime(med.expiry, "%d-%m-%Y")

        if exp_date < today:
            print(med)
            found = True

    if not found:
        print("No expired medicines found")



while True:
    print("\n========== PHARMACY MANAGEMENT SYSTEM ==========")
    print("1. Add Medicine")
    print("2. View Medicines")
    print("3. Search Medicine")
    print("4. Update Medicine")
    print("5. Delete Medicine")
    print("6. Restock Medicine")
    print("7. Sell Medicine")
    print("8. Return Medicine")
    print("9. Generate Bill")
    print("10. Low Stock Report")
    print("11. Out of Stock Medicines")
    print("12. Inventory Value")
    print("13. View Expired Medicines")
    print("14. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_medicine()

    elif choice == 2:
        view_medicines()

    elif choice == 3:
        search_medicine()

    elif choice == 4:
        update_medicine()

    elif choice == 5:
        delete_medicine()

    elif choice == 6:
        restock_medicine()

    elif choice == 7:
        sell_medicine()

    elif choice == 8:
        return_medicine()

    elif choice == 9:
        generate_bill()

    elif choice == 10:
        low_stock()

    elif choice == 11:
        out_of_stock()

    elif choice == 12:
        inventory_value()

    elif choice == 13:
        view_expired()

    elif choice == 14:
        print("Exiting...")
        break

    else:
        print("Invalid choice")