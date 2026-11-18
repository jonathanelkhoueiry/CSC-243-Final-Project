from Equipment import loaned
from datetime import date , timedelta
class LoanManager:
    def __init__(self):
        self.loans = loaned 
    def create_loan(self , equipment_id):
        borrow_date = date.today()
        due_date = borrow_date + timedelta(days=7)
        
        loaned[equipment_id] = {"Borrow Date":borrow_date, "Due Date":due_date}
        print("Loan successfully recorded.")
        print("Borrow Date:", borrow_date)
        print("Due Date:",due_date)
        
