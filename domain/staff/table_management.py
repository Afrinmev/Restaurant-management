import json
import logging


def table_management():

    while True:

        try:

            print("\n===== TABLE MANAGEMENT =====")
            print("1. View Tables")
            print("2. Book Table")
            print("3. Cancel Table Booking")
            print("4. Back")

            choice = input("Enter your choice: ")

            if choice == "1":

                with open("database/Table.json", "r") as file:
                    tables = json.load(file)

                for table in tables:
                    print(table)

            elif choice == "2":

                table_number = input("Enter table number: ")
                customer_name = input("Enter customer name: ")

                with open("database/Table.json", "r") as file:
                    tables = json.load(file)

                table = {
                    "table_number": table_number,
                    "customer_name": customer_name,
                    "status": "Booked"
                }

                tables.append(table)

                with open("database/Table.json", "w") as file:
                    json.dump(tables, file, indent=4)

                print("Table booked successfully!")

            elif choice == "3":

                table_number = input("Enter table number to cancel: ")
                customer_name = input("Enter customer name: ")

                with open("database/Table.json", "r") as file:
                    tables = json.load(file)

                found = False

                for table in tables:

                    if table["table_number"] == table_number and table["customer_name"] == customer_name:

                        tables.remove(table)
                        found = True
                        break

                if found:

                    with open("database/Table.json", "w") as file:
                        json.dump(tables, file, indent=4)

                    print("Table booking cancelled successfully!")

                else:
                    print("Booking not found!")

            elif choice == "4":
                break

            else:
                print("Invalid choice!")

        except FileNotFoundError:
            logging.exception("Table file not found")
            print("Table file not found")

        except json.JSONDecodeError:
            logging.exception("Invalid JSON data in Table.json")
            print("Table data is invalid")

        except Exception:
            logging.exception("Table management error")
            print("Something went wrong in table management")