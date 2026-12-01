
from Dictionary import equipment
from Equipment import Equipment, loaned, save_data, load_data
from LoanManager import LoanManager

loan_manager = LoanManager()


def display_menu():
    print("\n========================================")
    print("     EQUIPMENT MANAGEMENT SYSTEM")
    print("========================================")
    print("MAIN MENU")
    print("1. Browse and borrow equipment")
    print("2. Return equipment")
    print("3. View loans")
    print("4. Check overdue loans")
    print("5. Exit")
    print("========================================")


# Display equipment by category
def display_equipment_by_type():
    # Store unique equipment types
    types = set()
    for details in equipment.values():
        types.add(details["type"])
    print("\n========== EQUIPMENT TYPES ==========")
    # Display types in alphabetical order
    for item_type in sorted(types):
        print(item_type)
    print("====================================")
    chosen_type = input("Enter equipment type: ").strip()
    found = False
    print("\n========== EQUIPMENT LIST ==========")
    # Search for equipment belonging to the chosen type
    for equipment_id, details in equipment.items():
        if details["type"].lower() == chosen_type.lower():
            status = details["status"]
            if equipment_id in loaned:
                status = "On Loan"
            print(details["name"], "-", status)
            found = True
    print("====================================")
    # Handle invalid equipment types
    if not found:
        print("No equipment found for this type.")
        return None
    return chosen_type


# Find the ID of the selected equipment
def find_equipment_id(chosen_type):
    chosen_name = input("Enter equipment name: ").strip()
    for equipment_id, details in equipment.items():
        if details["type"].lower() == chosen_type.lower() and details["name"].strip().lower() == chosen_name.lower():
            return equipment_id
    print("[ERROR] Equipment not found.")
    return None

def borrow_equipment():
    chosen_type = display_equipment_by_type()
    if chosen_type is not None:
        equipment_id = find_equipment_id(chosen_type)
        if equipment_id is not None:
            # Create an equipment object
            item = Equipment(equipment_id)
            # Check if equipment needs maintenance
            if item.status == "Maintenance":
                print("This equipment is currently under maintenance.")
                print("Workers must repair it before it can be borrowed.")
            # Check if equipment is already borrowed
            elif equipment_id in loaned:
                print("This equipment is currently on loan.")
            # Borrow equipment if available
            elif item.status == "Available":
                item.borrow()
                loan_manager.create_loan(equipment_id)
                save_data()
                print("\n====================================")
                print("[SUCCESS] Successfully borrowed!")
                print(f"Your equipment ID is: {equipment_id}")
                print("Keep this ID to return your equipment.")
                print("====================================")
            else:
                print("[ERROR] Equipment is currently unavailable.")

def return_equipment():
    print("\n========== RETURN EQUIPMENT ==========")
    equipment_id = input("Enter your equipment ID: ").strip()
    # Check if equipment is currently borrowed
    if equipment_id in loaned:
        item = Equipment(equipment_id)
        print("\nWhat is the condition of the returned equipment?")
        print("1. Needs maintenance")
        print("2. Mint condition")
        condition = input("Enter your choice: ").strip()
        # Validate the condition
        if condition not in ["1", "2"]:
            print("[ERROR] Invalid choice. Please try again.")
            return
        # Return equipment and save changes
        item.return_equipment(condition)
        save_data()
        print("\n====================================")
        if condition == "1":
            print("[MAINTENANCE] Equipment sent for maintenance.")
            print("Workers can now inspect and repair the equipment.")
        else:
            print("[SUCCESS] Equipment returned successfully!")
            print("Equipment is now available for the next user.")
        print("====================================")
    else:
        print("[ERROR] No active loan found for this ID.")

def main():
    # Restore previously saved data
    load_data()
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            borrow_equipment()
        elif choice == "2":
            return_equipment()
        elif choice == "3":
            print("\n========== ACTIVE LOANS ==========")
            loan_manager.display_loans()
            print("==================================")
        elif choice == "4":
            print("\n========== OVERDUE LOANS ==========")
            loan_manager.check_overdue()
            print("===================================")
        elif choice == "5":
            print("\n====================================")
            print("Thank you for using the system!")
            print("Goodbye!")
            print("====================================")
            break
        else:
            print("[ERROR] Invalid choice. Please try again.")
        input("\nPress ENTER to return to the menu...")


if __name__ == "__main__":
    main()
