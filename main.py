import json


with open("transactions.json", "r") as file:
    data = json.load(file)

Budget = data["budget"]
transactions = data["transactions"]

if Budget == 0:
    Budget = float(input("Enter your starting budget:"))

data["budget"] = Budget

with open("transactions.json", "w") as file:
    json.dump(data, file, indent=4)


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

data["transactions"] = transactions

with open("transactions.json","w") as file:
    json.dump(data,file,indent=4)




def remain_amount():
    Balance = Budget
    for x in transactions:
       Balance=Balance+ x["amount"]

    return Balance
Balance=remain_amount()
print("total remaining balance: ",Balance)

 

def view_transactions():
    for index,transaction in enumerate(transactions,start=1):
        print(f"Transaction{index}")
        print("Category:", transaction["category"])
        print("Date:", transaction["time"])
        print("Reason:", transaction["reason"])
        print("Amount:", transaction["amount"])
        print("----------------------")
       

view_transactions()


def filtering():
    filters=input("please tell what u want to find ")
    for transaction in transactions:
        if transaction["category"].lower()==filters:
            print(transaction)
            


filtering()

 

def Delete_transaction():

    view_transactions()

    choice = int(input("Enter transaction number to delete: "))

    transactions.pop(choice - 1)

    data["transactions"] = transactions

    with open("transactions.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Transaction deleted successfully!")


Delete_transaction()