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

                print("\n" + "-" * 70)
                print(f"{'Food Name':<25}{'Category':<15}{'Half Price':<15}{'Full Price':<15}")
                print("-" * 70)

                for item in menu:
                    print(f"{item['name']:<25}{item['category']:<15}{item['half_price']:<15}{item['full_price']:<15}")

                print("-" * 70)

            elif choice == "2":

                name = input("Enter customer name: ")
                item_name = input("Enter food name: ")

                with open("database/Menu.json", "r") as file:
                    menu = json.load(file)

                found = False

                for item in menu:

                    if item["name"] == item_name:

                        found = True

                        print("1. Half")
                        print("2. Full")

                        size_choice = input("Select size: ")

                        if size_choice == "1":
                            size = "Half"
                            price = item["half_price"]

                        elif size_choice == "2":
                            size = "Full"
                            price = item["full_price"]

                        else:
                            print("Invalid size!")
                            break

                        quantity = int(input("Enter quantity: "))

                        if quantity <= 0:
                            print("Quantity must be greater than zero!")
                            break

                        order = {
                            "customer_name": name,
                            "item_name": item_name,
                            "size": size,
                            "quantity": quantity,
                            "price": price
                        }

                        with open("database/Order.json", "r") as file:
                            orders = json.load(file)

                        orders.append(order)

                        with open("database/Order.json", "w") as file:
                            json.dump(orders, file, indent=4)

                        print("Order placed successfully!")
                        break

                if not found:
                    print("Food item not found!")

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
            logging.exception("Invalid JSON data")
            print("File data is invalid")

        except ValueError:
            logging.exception("Invalid quantity entered")
            print("Please enter a valid number")

        except Exception:
            logging.exception("Order management error")
            print("Something went wrong in order management")