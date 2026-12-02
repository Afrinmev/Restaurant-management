import json
import logging
from validations.validator import check_name, check_email, check_password


def sign_up():

    print("\n===== SIGN UP =====")

    name = input("Enter your name: ")
    email = input("Enter your email: ")
    password = input("Enter your password: ")

    print("1. Admin")
    print("2. Staff")

    choice = input("Select your role: ")

    if choice == "1":
        role = "admin"

    elif choice == "2":
        role = "staff"

    else:
        print("Invalid choice")
        return

    if not check_name(name):
        print("Invalid name")
        return

    if not check_email(email):
        print("Invalid email")
        return

    if not check_password(password):
        print("Password must be at least 6 characters")
        return

    try:
        with open("database/User.json", "r") as file:
            users = json.load(file)

        for user in users:
            if user["email"] == email:
                print("Email already registered")
                return

        user = {
            "name": name,
            "email": email,
            "password": password,
            "role": role
        }

        users.append(user)

        with open("database/User.json", "w") as file:
            json.dump(users, file, indent=4)

        print("Sign Up Successful!")

    except FileNotFoundError:
        logging.exception("User file not found")
        print("User file not found")

    except json.JSONDecodeError:
        logging.exception("Invalid JSON data in User.json")
        print("User data is invalid")

    except Exception:
        logging.exception("Sign up error")
        print("Something went wrong during sign up")