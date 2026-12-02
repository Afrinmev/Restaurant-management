import json
import logging
from validations.validator import check_email, check_password


def sign_in():

    print("\n===== SIGN IN =====")

    email = input("Enter your email: ")
    password = input("Enter your password: ")

    if not check_email(email):
        print("Invalid email")
        return None

    if not check_password(password):
        print("Invalid password")
        return None

    try:
        with open("database/User.json", "r") as file:
            users = json.load(file)

    except FileNotFoundError:
        logging.exception("User file not found")
        print("No user registered yet")
        return None

    except json.JSONDecodeError:
        logging.exception("Invalid JSON data in User.json")
        print("No user data found")
        return None

    try:
        for user in users:

            if user["email"] == email and user.get("password") == password:
                print("Login Successful!")
                return user

        print("Invalid email or password")
        return None

    except Exception:
        logging.exception("Sign in error")
        print("Something went wrong during sign in")
        return None