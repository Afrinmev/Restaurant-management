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

        print("\n" + "-" * 65)
        print(f"{'Food':<20}{'Size':<10}{'Qty':<10}{'Price':<10}{'Amount':<10}")
        print("-" * 65)

        for order in orders:

            if order["customer_name"] == customer_name:

                for item in menu:

                    if item["name"] == order["item_name"]:

                        if order["size"] == "Half":
                            price = float(item["half_price"])

                        else:
                            price = float(item["full_price"])

                        quantity = int(order["quantity"])

                        amount = price * quantity

                        total = total + amount
                        found = True

                        print(f"{item['name']:<20}{order['size']:<10}{quantity:<10}{price:<10}{amount:<10}")

        print("-" * 65)

        if found:
            print("Total Bill:", total)

        else:
            print("No order found for this customer!")

        print("-" * 65)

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