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

                categories = ["Breakfast", "Lunch", "Dinner"]

                for category in categories:

                    print("\n")
                    print("=" * 70)
                    print(f"{category.upper():^70}")
                    print("=" * 70)

                    print(f"{'Food Name':<25}{'Half Price':<20}{'Full Price':<20}")
                    print("-" * 70)

                    found = False

                    for item in menu:

                        if item.get("category") == category:

                            print(f"{item['name']:<25}{item.get('half_price', 'N/A'):<20}{item.get('full_price', 'N/A'):<20}")
                            found = True

                    if not found:
                        print("No food items available")

                    print("-" * 70)

            elif choice == "2":

                name = input("Enter food name: ")

                print("1. Breakfast")
                print("2. Lunch")
                print("3. Dinner")

                category_choice = input("Select category: ")

                if category_choice == "1":
                    category = "Breakfast"

                elif category_choice == "2":
                    category = "Lunch"

                elif category_choice == "3":
                    category = "Dinner"

                else:
                    print("Invalid category!")
                    continue

                half_price = float(input("Enter half price: "))
                full_price = float(input("Enter full price: "))

                if half_price < 0 or full_price < 0:
                    print("Price cannot be negative!")
                    continue

                with open("database/Menu.json", "r") as file:
                    menu = json.load(file)

                item = {
                    "name": name,
                    "category": category,
                    "half_price": half_price,
                    "full_price": full_price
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

                        print("1. Breakfast")
                        print("2. Lunch")
                        print("3. Dinner")

                        category_choice = input("Select new category: ")

                        if category_choice == "1":
                            category = "Breakfast"

                        elif category_choice == "2":
                            category = "Lunch"

                        elif category_choice == "3":
                            category = "Dinner"

                        else:
                            print("Invalid category!")
                            break

                        half_price = float(input("Enter new half price: "))
                        full_price = float(input("Enter new full price: "))

                        if half_price < 0 or full_price < 0:
                            print("Price cannot be negative!")
                            break

                        item["category"] = category
                        item["half_price"] = half_price
                        item["full_price"] = full_price

                        found = True
                        break

                if found:

                    with open("database/Menu.json", "w") as file:
                        json.dump(menu, file, indent=4)

                    print("Menu updated successfully!")

                else:
                    print("Food item not found or details invalid!")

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

        except ValueError:
            logging.exception("Invalid price")
            print("Please enter valid numbers")

        except Exception:
            logging.exception("Menu management error")
            print("Something went wrong in menu management")