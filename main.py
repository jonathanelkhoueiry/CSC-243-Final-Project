
from Dictionary import equipment
from Equipment import Equipment, loaned, save_data, load_data
from LoanManager import LoanManager


# COLOURS
CYAN = "\033[96m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"
BOLD = "\033[1m"


loan_manager = LoanManager()


# HEADER
def display_header():
    print(CYAN + "=" * 50)
    print("          EQUIPMENT MANAGEMENT SYSTEM")
    print("=" * 50 + RESET)


# MENU
def display_menu():
    print(BOLD + "\nMAIN MENU" + RESET)
    print(CYAN + "[1]" + RESET + " Browse and borrow equipment")
    print(CYAN + "[2]" + RESET + " Return equipment")
    print(CYAN + "[3]" + RESET + " View loans")
    print(CYAN + "[4]" + RESET + " Check overdue loans")
    print(RED + "[5]" + RESET + " Exit")
    print("-" * 50)


# DISPLAY EQUIPMENT TYPES
def display_equipment_by_type():

    print(BLUE + "\nAVAILABLE EQUIPMENT TYPES" + RESET)
    print("-" * 50)

    types = set()

    for details in equipment.values():
        types.add(details["type"])

    for item_type in sorted(types):
        print(CYAN + "  > " + RESET + item_type)

    chosen_type = input(YELLOW + "\nEnter equipment type: " + RESET).strip()

    found = False

    print(BLUE + f"\nEQUIPMENT BELONGING TO {chosen_type.upper()}" + RESET)
    print("-" * 50)

    for equipment_id, details in equipment.items():

        if details["type"].lower() == chosen_type.lower():

            status = details["status"]

            if equipment_id in loaned:
                status = "On Loan"

            if status == "Available":
                colour = GREEN
            elif status == "Maintenance":
                colour = YELLOW
            else:
                colour = RED
            print(f"{details['name']:<30} {colour}{status}{RESET}")

            found = True

    if not found:
        print(RED + "No equipment found for this type." + RESET)
        return None

    return chosen_type


# FIND EQUIPMENT ID
def find_equipment_id(chosen_type):

    chosen_name = input(YELLOW + "\nEnter equipment name: " + RESET).strip()

    for equipment_id, details in equipment.items():

        if (details["type"].lower() == chosen_type.lower()
                and details["name"].strip().lower() == chosen_name.lower()):

            return equipment_id

    print(RED + "\n[ERROR] Equipment not found." + RESET)
    return None


# BORROW EQUIPMENT
# BORROW EQUIPMENT
def borrow_equipment():

    chosen_type = display_equipment_by_type()

    if chosen_type is not None:

        equipment_id = find_equipment_id(chosen_type)

        if equipment_id is not None:

            item = Equipment(equipment_id)

            if item.status == "Maintenance":

                print(YELLOW + "\n[MAINTENANCE] This equipment is currently under maintenance." + RESET)
                print("Workers must repair it before it can be borrowed.")

            elif equipment_id in loaned:

                print(RED + "\n[ERROR] This equipment is currently on loan." + RESET)

            elif item.status == "Available":

                item.borrow()
                loan_manager.create_loan(equipment_id)
                save_data()
                print(GREEN + BOLD + "\n[SUCCESS] Successfully borrowed!" + RESET)
                print(CYAN + f"Your equipment ID is: {equipment_id}" + RESET)
                print(YELLOW + "Keep this ID to return your equipment." + RESET)

            else:

                print(RED + "\n[ERROR] Equipment is currently unavailable." + RESET)
# RETURN EQUIPMENT
def return_equipment():

    equipment_id = input(YELLOW + "\nEnter your equipment ID: " + RESET).strip()

    if equipment_id in loaned:

        item = Equipment(equipment_id)

        print(YELLOW + "\nWhat is the condition of the returned equipment?" + RESET)
        print(CYAN + "[1]" + RESET + " Needs maintenance / Repairs")
        print(CYAN + "[2]" + RESET + " Mint condition (Ready for next user)")

        condition = input(YELLOW + "\nEnter your choice: " + RESET).strip()

        if condition not in ["1", "2"]:
            print(RED + "\n[ERROR] Invalid choice. Please try again." + RESET)
            return

        item.return_equipment(condition)
        save_data()

        if condition == "1":
            print(YELLOW + "\n[MAINTENANCE] Equipment has been sent for maintenance." + RESET)
            print("Workers can now inspect and repair the equipment.")

        else:
            print(GREEN + "\n[SUCCESS] Equipment returned successfully!" + RESET)
            print("Equipment is now available for the next user.")

    else:
        print(RED + "\n[ERROR] No active loan found for this ID." + RESET)

# MAIN PROGRAM
def main():
    load_data()
    while True:

        display_header()
        display_menu()

        choice = input(YELLOW + "\nEnter your choice: " + RESET).strip()

        if choice == "1":

            borrow_equipment()

        elif choice == "2":

            return_equipment()

        elif choice == "3":

            loan_manager.display_loans()

        elif choice == "4":

            loan_manager.check_overdue()

        elif choice == "5":

            print(GREEN + "\nThank you for using the system!" + RESET)
            print(CYAN + "Goodbye!" + RESET)
            break

        else:

            print(RED + "\n[ERROR] Invalid choice. Please try again." + RESET)

        input(YELLOW + "\nPress ENTER to return to the menu..." + RESET)


if __name__ == "__main__":
    main()
