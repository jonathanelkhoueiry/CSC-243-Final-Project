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
                        equipment[self.equipment_id]["status"] = "On Loan"
                        loaned[self.equipment_id] = {"name": self.name,"borrow_date": date.today(),"due_date": date.today() + timedelta(days=7)}
                        print("Item is available. Now it's on loan.")
                        return True
                        
                else:
                    print("Item is not available.")
                    return False
            else:
                print("This item is already loaned.")
                return False
        else:
            print("ID not found.")
            return False
    def return_equipment(self, condition):
        if self.equipment_id in equipment:
            if self.equipment_id in loaned:
                del loaned[self.equipment_id]
                if condition == "1":
                    equipment[self.equipment_id]["status"] = "Maintenance"
                    self.status = "Maintenance"
                    print("Item returned and sent for maintenance.")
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
    def get_details(self):
        if self.equipment_id in equipment:
            print(f"Name of {self.equipment_id} is: {self.name}")
            print(f"Equipment of {self.equipment_id} is: {self.etype}")
        else:
            print("ID not found.")
