import json
import logging


def inventory_management():

    while True:

        try:

            print("\n===== INVENTORY MANAGEMENT =====")
            print("1. View Inventory")
            print("2. Add Inventory")
            print("3. Update Inventory")
            print("4. Delete Inventory")
            print("5. Back")

            choice = input("Enter your choice: ")

            if choice == "1":

                with open("database/Inventory.json", "r") as file:
                    inventory = json.load(file)

                print(inventory)

            elif choice == "2":

                name = input("Enter item name: ")
                quantity = input("Enter quantity: ")

                item = {
                    "name": name,
                    "quantity": quantity
                }

                with open("database/Inventory.json", "r") as file:
                    inventory = json.load(file)

                inventory.append(item)

                with open("database/Inventory.json", "w") as file:
                    json.dump(inventory, file, indent=4)

                print("Inventory added successfully!")

            elif choice == "3":

                name = input("Enter item name to update: ")

                with open("database/Inventory.json", "r") as file:
                    inventory = json.load(file)

                found = False

                for item in inventory:

                    if item["name"] == name:

                        quantity = input("Enter new quantity: ")

                        item["quantity"] = quantity
                        found = True
                        break

                if found:

                    with open("database/Inventory.json", "w") as file:
                        json.dump(inventory, file, indent=4)

                    print("Inventory updated successfully!")

                else:
                    print("Item not found!")

            elif choice == "4":

                name = input("Enter item name to delete: ")

                with open("database/Inventory.json", "r") as file:
                    inventory = json.load(file)

                found = False

                for item in inventory:

                    if item["name"] == name:

                        inventory.remove(item)
                        found = True
                        break

                if found:

                    with open("database/Inventory.json", "w") as file:
                        json.dump(inventory, file, indent=4)

                    print("Inventory deleted successfully!")

                else:
                    print("Item not found!")

            elif choice == "5":
                break

            else:
                print("Invalid choice!")

        except FileNotFoundError:
            logging.exception("Inventory file not found")
            print("Inventory file not found")

        except json.JSONDecodeError:
            logging.exception("Invalid JSON data in Inventory.json")
            print("Inventory data is invalid")

        except Exception:
            logging.exception("Inventory management error")
            print("Something went wrong in inventory management")