import os
from Dictionary import equipment
print(os.getcwd())
class Equipment:
    def __init__(self, equipment_id ,etype, name ):
        self.equipment_id = equipment_id
        self.etype = etype
        self.name = name
        self.status = "available"
    def is_available(self ,equipment_id):
        if equipment_id in equipment:
            return equipment[equipment_id]["status"]
        else:
            return "The given ID is not found."


test1= Equipment("0001","Hiking","Hiking Backpack")
test1.is_available("0002")