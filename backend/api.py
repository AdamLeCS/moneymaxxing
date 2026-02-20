from fastapi import FastAPI

debts = []
class debt:
    def __init__(self, amount, rate, debt_list):
        self.amount = amount
        self.rate = rate
        self.update_list(self, debt_list)
    
    def update_list(self, debt_list):
        debt_list.append(self)

    def add_interest(self, compounding_frequency):
        interest_amount = self.amount * self.rate / 100 / compounding_frequency
        self.amount += interest_amount

    def pay_balance(self, amount):
        self.amount -= amount

def time_to_pay(debts):
    debts_copy = debts.copy()
    num_debts = len(debts_copy)
    while (num_debts > 0):
        # find the highest debt card
        max_index = 0
        for i in range(num_debts):
            if (debts_copy[i].amount == 0): # skip 0
                continue
            if (debts_copy[i].rate > debts_copy[max_index].rate):
                max_index = i



        
app = FastAPI(title="moneymaxxer", version="1.0.0")

@app.get("/")
def root():
    return {"ping": "pong"}

@app.post("/submit")
def everything():
    return {"yes": "no"}