import json
import logging
from validations.validator import check_name, check_email, check_password


def staff_management():

    while True:

        try:

            print("\n===== STAFF MANAGEMENT =====")
            print("1. View Staff")
            print("2. Add Staff")
            print("3. Update Staff")
            print("4. Delete Staff")
            print("5. Back")

            choice = input("Enter your choice: ")

            if choice == "1":

                with open("database/User.json", "r") as file:
                    users = json.load(file)

                print("\n" + "-" * 60)
                print(f"{'Name':<20}{'Email':<40}")
                print("-" * 60)

                for user in users:

                    if user["role"] == "staff":
                        print(f"{user['name']:<20}{user['email']:<40}")

                print("-" * 60)

            elif choice == "2":

                name = input("Enter staff name: ")
                email = input("Enter staff email: ")
                password = input("Enter staff password: ")

                if not check_name(name):
                    print("Invalid name")
                    continue

                if not check_email(email):
                    print("Invalid email")
                    continue

                if not check_password(password):
                    print("Password must be at least 6 characters")
                    continue

                with open("database/User.json", "r") as file:
                    users = json.load(file)

                for user in users:

                    if user["email"] == email:
                        print("Email already registered")
                        break

                else:

                    staff = {
                        "name": name,
                        "email": email,
                        "password": password,
                        "role": "staff"
                    }

                    users.append(staff)

                    with open("database/User.json", "w") as file:
                        json.dump(users, file, indent=4)

                    print("Staff added successfully!")

            elif choice == "3":

                email = input("Enter staff email to update: ")

                with open("database/User.json", "r") as file:
                    users = json.load(file)

                found = False

                for user in users:

                    if user["email"] == email and user["role"] == "staff":

                        name = input("Enter new name: ")
                        new_email = input("Enter new email: ")
                        password = input("Enter new password: ")

                        if not check_name(name):
                            print("Invalid name")
                            break

                        if not check_email(new_email):
                            print("Invalid email")
                            break

                        if not check_password(password):
                            print("Password must be at least 6 characters")
                            break

                        duplicate = False

                        for other in users:

                            if other["email"] == new_email and other != user:
                                duplicate = True
                                break

                        if duplicate:
                            print("Email already registered")
                            break

                        user["name"] = name
                        user["email"] = new_email
                        user["password"] = password

                        found = True
                        break

                if found:

                    with open("database/User.json", "w") as file:
                        json.dump(users, file, indent=4)

                    print("Staff updated successfully!")

                else:
                    print("Staff not found or details invalid!")

            elif choice == "4":

                email = input("Enter staff email to delete: ")

                with open("database/User.json", "r") as file:
                    users = json.load(file)

                found = False

                for user in users:

                    if user["email"] == email and user["role"] == "staff":

                        users.remove(user)
                        found = True
                        break

                if found:

                    with open("database/User.json", "w") as file:
                        json.dump(users, file, indent=4)

                    print("Staff deleted successfully!")

                else:
                    print("Staff not found!")

            elif choice == "5":
                break

            else:
                print("Invalid choice!")

        except FileNotFoundError:
            logging.exception("User file not found in staff management")
            print("User file not found")

        except json.JSONDecodeError:
            logging.exception("Invalid JSON data in User.json")
            print("User data is invalid")

        except Exception:
            logging.exception("Staff management error")
            print("Something went wrong in staff management")