import json
import os

items = []
amounts = []

if os.path.exists("expenses.json"):
    with open("expenses.json", "r") as file:
        data = json.load(file)
    items = data["items"]
    amounts = data["amounts"]
    


def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump({"items": items, "amounts": amounts}, file)


def add_expense():
    name = input("What did you buy? ")
    try:
        amount = float(input("Amount of the item bought: "))
    except ValueError:
        print("enter a valid input!")
        return
    items.append(name)
    amounts.append(amount)
    save_expenses()


def list_expenses():
    for i in range(len(items)):
        print(i + 1, ".", items[i], "-", amounts[i])
    print("Total:", sum(amounts))


def delete_expenses():
    list_expenses()
    try:
        number = int(input("enter number to delete:"))
    except ValueError:
        print("enter a valid input!")
        return
    if 1 <= number <= len(items):
        index = number - 1
        items.pop(index)
        amounts.pop(index)
        print("deleted")
        save_expenses()
    else:
        print("no expense with that number")
    
    
while True:
    choice = input("1 = Add, 2 = List, 3 = Exit , 4 = delete: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        list_expenses()
    elif choice == "3":
        break
    elif choice == "4":
        delete_expenses()
