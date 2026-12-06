import json
import logging
from datetime import datetime
from validations.validator import check_email, check_password


def sign_in(role):

    print("\n===== SIGN IN =====")

    try:
        with open("database/User.json", "r") as file:
            users = json.load(file)

        if len(users) == 0:

            admin = {
                "name": "Afrin",
                "email": "afrin@gmail.com",
                "password": "afrin123",
                "role": "admin"
            }

            users.append(admin)

            with open("database/User.json", "w") as file:
                json.dump(users, file, indent=4)

            print("Default Admin account created!")

    except FileNotFoundError:
        logging.exception("User file not found")
        print("User file not found")
        return None

    except json.JSONDecodeError:
        logging.exception("Invalid JSON data in User.json")
        print("User data is invalid")
        return None

    email = input("Enter your email: ")
    password = input("Enter your password: ")

    if not check_email(email):
        print("Invalid email")
        return None

    if not check_password(password):
        print("Invalid password")
        return None

    try:
        for user in users:

            if user["email"] == email and user["password"] == password and user["role"] == role:

                print("Login Successful!")

                current_time = datetime.now()

                print("Date:", current_time.strftime("%d-%m-%Y"))
                print("Time:", current_time.strftime("%I:%M:%S %p"))

                return user

        print("Invalid email or password")
        return None

    except Exception:
        logging.exception("Sign in error")
        print("Something went wrong during sign in")
        return None