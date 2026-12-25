transactions=[]
Budget = float(input("please enter the total capital you have:"))


def transaction_details():
    category=input("enter the name of article bought:")
    time=input("note time in dd/mm:")
    description=input("whats the reason/occasion:")

    details = {
    "category": category,
    "time": time,
    "reason": description
}
    return details



def money_flow():
    amount = float(input("Enter transaction amount (+ for incoming, - for outgoing): "))
    
    pay_details=transaction_details()
    pay_details["amount"]=amount

    return pay_details

expense_record=money_flow()
transactions.append(expense_record)


print(transactions)

def remain_amount():
    Balance = Budget
    for x in transactions:
       Balance=Balance+ x["amount"]

    return Balance
Balance=remain_amount()
print(Balance)


     



   

