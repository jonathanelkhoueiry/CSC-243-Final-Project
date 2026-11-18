from Dictionary import equipment
from datetime import date, timedelta
loaned ={}
class Equipment:
    def __init__(self, equipment_id):
        self.equipment_id = equipment_id
        if equipment_id in equipment:
            self.etype = equipment[equipment_id]["type"]
            self.name = equipment[equipment_id]["name"]
            self.status = equipment[equipment_id]["status"]
    def is_available(self):
        if self.equipment_id in equipment:
            return self.status
        else:
            return "The given ID is not found."
    def borrow(self):
        if self.equipment_id in equipment:
            if self.equipment_id not in loaned:
                if self.status == "Available":
                        self.status = "On Loan"
                        loaned[self.equipment_id] = {"name": self.name,"borrow_date": date.today(),"due_date": date.today() + timedelta(days=7)}
                        print("Item is available. Now it's on loan.")
                        print(f"Borrow date: {loaned[self.equipment_id]['borrow_date']}")
                        print(f"Due date: {loaned[self.equipment_id]['due_date']}")
                else:
                    print("Item is not available.")
            else:
                print("This item is already loaned.")
        else:
            print("ID not found.")
    def return_equipment(self):
        if self.equipment_id in equipment:
            if self.equipment_id in loaned:
                del loaned[self.equipment_id]
                equipment[self.equipment_id]["status"] = "Available"
                self.status = "Available"
                print("Item returned.")
            else:
                print("Item was not on loan.")
        else:
            print("ID not found.")
    def get_details(self):
        if self.equipment_id in equipment:
            print(f"Name of {self.equipment_id} is: {self.name}")
            print(f"Equipment of {self.equipment_id} is: {self.etype}")
        else:
            print("ID not found.")
