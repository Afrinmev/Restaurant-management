from authentication.sign_in import sign_in
from authentication.sign_up import sign_up
from domain.Admin.admin_dashboard import admin_dashboard
from domain.staff.staff_dashboard import staff_dashboard


def main_menu():

    while True:

        print("\n===== RESTAURANT MANAGEMENT SYSTEM =====")
        print("1. Sign Up")
        print("2. Sign In")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            sign_up()

        elif choice == "2":

            user = sign_in()

            if user is not None:

                if user["role"] == "admin":
                    admin_dashboard()

                elif user["role"] == "staff":
                    staff_dashboard()

        elif choice == "3":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")