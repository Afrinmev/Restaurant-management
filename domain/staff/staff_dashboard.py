from domain.staff.order_management import order_management
from domain.staff.table_management import table_management
from domain.staff.billing import billing


def staff_dashboard():

    while True:

        print("\n===== STAFF DASHBOARD =====")
        print("1. Order Management")
        print("2. Table Management")
        print("3. Billing")
        print("4. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            order_management()

        elif choice == "2":
            table_management()

        elif choice == "3":
            billing()

        elif choice == "4":
            print("Staff Logout")
            break

        else:
            print("Invalid choice!")