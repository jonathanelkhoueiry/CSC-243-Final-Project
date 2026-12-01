from Dictionary import equipment
from Equipment import loaned
from datetime import date , timedelta
class LoanManager:
    def __init__(self):
        self.loans = loaned 
#Create Loan , it checks the date today and sets it in a variable then it adds 7 days and adds that to a different variable and display the due dates 
    def create_loan(self , equipment_id):
        borrow_date = date.today()
        due_date = borrow_date + timedelta(days=7)
        loaned[equipment_id] = {"borrow_date":borrow_date, "due_date":due_date}
        print("Loan successfully recorded.")
        print("Borrow Date:", borrow_date)
        print("Due Date:",due_date)
    # Display all active loans
    def display_loans(self):
        print("\n============== CURRENT LOANS ==============")
        if not loaned:
            print("There are no current loans.")
            return

        for equipment_id, details in loaned.items():
            equipment_name = equipment[equipment_id]["name"]
            print("\n-----------------------------------")
            print("Equipment Name:", equipment_name)
            print("Equipment ID:", equipment_id)
            print("Borrow date:", details["borrow_date"])
            print("Due date:", details["due_date"])
            print("-----------------------------------")
    # Check which loans have passed their due date
    def check_overdue(self):
        print("\n========== OVERDUE LOANS ==========")
        found = False
        for equipment_id, details in loaned.items():
            if date.today() > details["due_date"]:
                print("\nEquipment ID:", equipment_id)
                print("Borrow date:", details["borrow_date"])
                print("Due date:", details["due_date"])
                print("Status: OVERDUE")
                found = True
        if not found:
            print("No overdue equipment.")
