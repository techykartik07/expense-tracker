items = []
amounts = []


def add_expense():
    name = input("What did you buy? ")
    amount = float(input("Amount of the item bought: "))
    items.append(name)
    amounts.append(amount)


def list_expenses():
    for i in range(len(items)):
        print(i + 1, ".", items[i], "-", amounts[i])
    print("Total:", sum(amounts))


while True:
    choice = input("1 = Add, 2 = List, 3 = Exit: ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        list_expenses()
    elif choice == "3":
        break