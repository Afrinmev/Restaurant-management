from authentication.sign_in import sign_in
from authentication.sign_up import sign_up
from domain.Admin.admin_dashboard import admin_dashboard
from domain.staff.staff_dashboard import staff_dashboard


def main_menu():

    while True:

        print("\n===== RESTAURANT MANAGEMENT SYSTEM =====")
        print("1. Admin Login")
        print("2. Staff Sign Up")
        print("3. Staff Login")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            user = sign_in("admin")

            if user is not None:
                admin_dashboard()

        elif choice == "2":
            sign_up()

        elif choice == "3":

            user = sign_in("staff")

            if user is not None:
                staff_dashboard()

        elif choice == "4":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")