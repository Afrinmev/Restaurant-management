from domain.Admin.inventory_management import inventory_management
from domain.Admin.menu_management import menu_management
from domain.Admin.staff_management import staff_management


def admin_dashboard():

    while True:

        print("\n===== ADMIN DASHBOARD =====")
        print("1. Inventory Management")
        print("2. Menu Management")
        print("3. Staff Management")
        print("4. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            inventory_management()

        elif choice == "2":
            menu_management()

        elif choice == "3":
            staff_management()

        elif choice == "4":
            print("Admin Logout")
            break

        else:
            print("Invalid choice!")


# class myclass:
#     def __init__(self,name,class_name,roll_no):
#          self.name=name
#          self.class_name=class_name
#          self.roll_no=roll_no
#     def student(self):
#         print("name",self.name) 
#         print("class_name",self.class_name) 
#         print("roll_no",self.roll_no)

# myclass=("name","class_name",1)

# myclass.student

 