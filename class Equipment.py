from Dictionary import equipment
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
    if self.equipment_id not in loaned:

        if self.status == "Available":
            self.status = "On Loan"

            loaned[self.equipment_id] = self.name

            print("Item is available. Now it's on loan.")

        else:
            print("Item is not available.")

    else:
        print("This item is already loaned.")
    
