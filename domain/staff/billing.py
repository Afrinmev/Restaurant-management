import json
import logging


def billing():

    try:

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

    except FileNotFoundError:
        logging.exception("Order or Menu file not found")
        print("Required file not found")

    except json.JSONDecodeError:
        logging.exception("Invalid JSON data in billing")
        print("File data is invalid")

    except ValueError:
        logging.exception("Invalid price or quantity in billing")
        print("Invalid price or quantity")

    except Exception:
        logging.exception("Billing error")
        print("Something went wrong during billing")