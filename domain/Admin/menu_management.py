import json
import logging


def menu_management():

    while True:

        try:

            print("\n===== MENU MANAGEMENT =====")
            print("1. View Menu")
            print("2. Add Menu Item")
            print("3. Update Menu")
            print("4. Delete Menu")
            print("5. Back")

            choice = input("Enter your choice: ")

            if choice == "1":

                with open("database/Menu.json", "r") as file:
                    menu = json.load(file)

                for item in menu:
                    print(item)

            elif choice == "2":

                name = input("Enter food name: ")
                price = input("Enter food price: ")

                with open("database/Menu.json", "r") as file:
                    menu = json.load(file)

                item = {
                    "name": name,
                    "price": price
                }

                menu.append(item)

                with open("database/Menu.json", "w") as file:
                    json.dump(menu, file, indent=4)

                print("Menu item added successfully!")

            elif choice == "3":

                name = input("Enter food name to update: ")

                with open("database/Menu.json", "r") as file:
                    menu = json.load(file)

                found = False

                for item in menu:

                    if item["name"] == name:

                        price = input("Enter new price: ")

                        item["price"] = price
                        found = True
                        break

                if found:

                    with open("database/Menu.json", "w") as file:
                        json.dump(menu, file, indent=4)

                    print("Menu updated successfully!")

                else:
                    print("Food item not found!")

            elif choice == "4":

                name = input("Enter food name to delete: ")

                with open("database/Menu.json", "r") as file:
                    menu = json.load(file)

                found = False

                for item in menu:

                    if item["name"] == name:

                        menu.remove(item)
                        found = True
                        break

                if found:

                    with open("database/Menu.json", "w") as file:
                        json.dump(menu, file, indent=4)

                    print("Menu item deleted successfully!")

                else:
                    print("Food item not found!")

            elif choice == "5":
                break

            else:
                print("Invalid choice!")

        except FileNotFoundError:
            logging.exception("Menu file not found")
            print("Menu file not found")

        except json.JSONDecodeError:
            logging.exception("Invalid JSON data in Menu.json")
            print("Menu data is invalid")

        except Exception:
            logging.exception("Menu management error")
            print("Something went wrong in menu management")