from fastapi import FastAPI

debts = []

class Debt:
    def __init__(self, amount, rate, debt_list):
        self.amount = amount
        self.rate = rate
        debt_list.append(self)

    def add_interest(self, compounding_frequency):
        interest_amount = self.amount * self.rate / 100 / compounding_frequency
        self.amount += interest_amount

    def pay_balance(self, amount):
        overflow = 0
        self.amount -= amount
        if (self.amount < 0):
            overflow = self.amount * -1
            self.amount = 0
        return overflow

def time_to_pay(debts, payment_amount):
    debts_copy = debts.copy()
    num_debts = len(debts_copy)
    num_months = 0
    overflow = 0 # if payment makes card debt 0, overflow will go to next card
    while (num_debts > 0):
        num_months += 1
        max_index = get_next_card(debts_copy)
        overflow = debts_copy[max_index].pay_balance(payment_amount)
        while (overflow != 0 and num_debts > 0):
            if (debts_copy[max_index].amount == 0):
                num_debts -= 1
                max_index = get_next_card(debts_copy)
            overflow = debts_copy[max_index].pay_balance(overflow)
        
        for i in range(len(debts_copy)):
            debts_copy[i].add_interest(12)
        
        print(f"After month {num_months}:")
        # print debts for testing purposes
        for i in range(len(debts)):
            print(f"Card {i} balance: {debts_copy[i].amount}")
            print(f"Card {i} rate: {debts_copy[i].rate}")
    return num_months
        
def get_next_card(debts):
    max_index = 0
    for i in range(len(debts)):
        if (debts[i].amount == 0):
            continue
        if (debts[i].rate > debts[max_index].rate):
            max_index = i
    return max_index

# testing purposes
debt1 = Debt(900, 15, debts)
debt2 = Debt(600, 20, debts)
print("Starting balances")
print(f"Card 0 balance: 900")
print(f"Card 0 rate: 15")
print("Card 1 balance: 600")
print("Card 1 rate: 20")

print(time_to_pay(debts, 800))


# uvicorn main:app --refresh
app = FastAPI(title="moneymaxxer", version="1.0.0")

@app.get("/")
def root():
    return {"ping": "pong"}

@app.post("/submit")
def everything():
    return {"yes": "no"}