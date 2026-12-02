import json
import logging


def order_management():

    while True:

        try:

            print("\n===== ORDER MANAGEMENT =====")
            print("1. View Menu")
            print("2. Place Order")
            print("3. View Orders")
            print("4. Cancel Order")
            print("5. Back")

            choice = input("Enter your choice: ")

            if choice == "1":

                with open("database/Menu.json", "r") as file:
                    menu = json.load(file)

                for item in menu:
                    print(item)

            elif choice == "2":

                name = input("Enter customer name: ")
                item_name = input("Enter food name: ")
                quantity = int(input("Enter quantity: "))

                with open("database/Order.json", "r") as file:
                    orders = json.load(file)

                order = {
                    "customer_name": name,
                    "item_name": item_name,
                    "quantity": quantity
                }

                orders.append(order)

                with open("database/Order.json", "w") as file:
                    json.dump(orders, file, indent=4)

                print("Order placed successfully!")

            elif choice == "3":

                with open("database/Order.json", "r") as file:
                    orders = json.load(file)

                for order in orders:
                    print(order)

            elif choice == "4":

                name = input("Enter customer name: ")
                item_name = input("Enter food name to cancel: ")

                with open("database/Order.json", "r") as file:
                    orders = json.load(file)

                found = False

                for order in orders:

                    if order["customer_name"] == name and order["item_name"] == item_name:

                        orders.remove(order)
                        found = True
                        break

                if found:

                    with open("database/Order.json", "w") as file:
                        json.dump(orders, file, indent=4)

                    print("Order cancelled successfully!")

                else:
                    print("Order not found!")

            elif choice == "5":
                break

            else:
                print("Invalid choice!")

        except FileNotFoundError:
            logging.exception("Menu or Order file not found")
            print("Required file not found")

        except json.JSONDecodeError:
            logging.exception("Invalid JSON data in Menu or Order file")
            print("File data is invalid")

        except ValueError:
            logging.exception("Invalid quantity entered")
            print("Please enter a valid number")

        except Exception:
            logging.exception("Order management error")
            print("Something went wrong in order management")