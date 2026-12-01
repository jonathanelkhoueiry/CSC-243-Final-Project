from Dictionary import equipment
from datetime import date, timedelta
from pathlib import Path
# Store all active loans in a shared dictionary
loaned ={}
# Keep the save file in the same folder as this program
SAVE_FILE = Path(__file__).with_name("saved_data.txt")

# Save the current equipment and loan information
def save_data():
    # Open in write mode to replace old saved information
    with open(SAVE_FILE, "w") as file:
        # Go through every equipment ID and its details
        for equipment_id, details in equipment.items():
            # Check if the equipment is currently borrowed
            if equipment_id in loaned:
                # Get the borrowing and due dates
                borrow_date = loaned[equipment_id]["borrow_date"]
                due_date = loaned[equipment_id]["due_date"]
                # Write the ID, status and dates separated by |
                file.write(f"{equipment_id}|On Loan|{borrow_date}|{due_date}\n")
            # Check if the equipment is under maintenance
            elif details["status"] == "Maintenance":
                # Save maintenance status without loan dates
                file.write(f"{equipment_id}|Maintenance\n")

# Restore saved information when the program starts
def load_data():
    # Check if the file exists before opening it
    if SAVE_FILE.exists():
        # Open the saved file in read mode
        with open(SAVE_FILE, "r") as file:
            # Read each line of the file
            for line in file:
                # Remove whitespace and split the line into a list
                parts = line.strip().split("|")
                # Get the ID and status from the list
                equipment_id = parts[0]
                status = parts[1]
                # Restore the status in the equipment dictionary
                equipment[equipment_id]["status"] = status
                # Restore loan details only for borrowed equipment
                if status == "On Loan":
                    # Convert saved date strings back into date objects
                    loaned[equipment_id] = {
                        "borrow_date": date.fromisoformat(parts[2]),
                        "due_date": date.fromisoformat(parts[3])
                    }
class Equipment:
    def __init__(self, equipment_id):
        self.equipment_id = equipment_id
        if equipment_id in equipment:
            self.etype = equipment[equipment_id]["type"]
            self.name = equipment[equipment_id]["name"]
            self.status = equipment[equipment_id]["status"]
    def borrow(self):
        if self.equipment_id in equipment:
            # Make sure the equipment is not already borrowed
            if self.equipment_id not in loaned:
                if self.status == "Available":
                        # Update the status of both the object and the dictionary
                        self.status = "On Loan"
                        equipment[self.equipment_id]["status"] = "On Loan"
                        # Create a loan record with a seven-day borrowing period
                        loaned[self.equipment_id] = {"name": self.name,"borrow_date": date.today(),"due_date": date.today() + timedelta(days=7)}
                        print("Item is available. Now it's on loan.")
                        return True
                 # The equipment exists but is not available       
                else:
                    print("Item is not available.")
                    return False
            # The equipment is already borrowed
            else:
                print("This item is already loaned.")
                return False
        # The equipment ID does not exist
        else:
            print("ID not found.")
            return False
    def return_equipment(self, condition):
        if self.equipment_id in equipment:
            if self.equipment_id in loaned:
                del loaned[self.equipment_id]
                # Condition 1 means the equipment needs maintenance
                if condition == "1":
                    equipment[self.equipment_id]["status"] = "Maintenance"
                    self.status = "Maintenance"
                    print("Item returned and sent for maintenance.")
                # Condition 2 means the equipment is ready to borrow again
                elif condition == "2":
                    equipment[self.equipment_id]["status"] = "Available"
                    self.status = "Available"
                    print("Item returned in mint condition. Now available.")
                return True
            else:
                print("Item was not on loan.")
                return False
        else:
            print("ID not found.")
            return False
