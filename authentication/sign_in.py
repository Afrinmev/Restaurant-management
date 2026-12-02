import json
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
        print("No user registered yet")
        return None

    except json.JSONDecodeError:
        print("No user data found")
        return None

    for user in users:

        if user["email"] == email and user.get("password") == password:
            print("Login Successful!")
            return user

    print("Invalid email or password")
    return None