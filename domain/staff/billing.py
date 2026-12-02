import json


def billing():

    print("\n===== BILLING =====")

    customer_name = input("Enter customer name: ")

    with open("database/Order.json", "r") as file:
        orders = json.load(file)

    with open("database/Menu.json", "r") as file:
        menu = json.load(file)

    total = 0
    found = False

    for order in orders:

        if order["customer_name"] == customer_name:

            for item in menu:

                if item["name"] == order["item_name"]:

                    price = float(item["price"])
                    quantity = int(order["quantity"])

                    amount = price * quantity
                    total = total + amount
                    found = True

                    print(item["name"], quantity, amount)

    print("----------------------")

    if found:
        print("Total Bill:", total)

    else:
        print("No order found for this customer!")

    print("----------------------")