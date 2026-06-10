import tkinter as tk
from tkinter import messagebox

# Import department menus
from depot import DepotMenu
from supply import SupplyMenu
from IT import ITMenu
from maintenance import MaintenanceMenu
from system_admin import SystemAdminMenu


class MainApp:

    def __init__(self):
        self.window = tk.Tk()
        self.window.title("GB Manufacturing Login")
        self.window.state("zoomed")
        self.window.configure(bg="#1e1e1e")

        # ---------------- DEFAULT USERS (RESTORED) ----------------
        self.USERS = {
            "depot": {
                "password": "123depot",
                "employee_id": "EMPD1",
                "department": "Depot"
            },
            "main": {
                "password": "123main",
                "employee_id": "EMPM1",
                "department": "Maintenance"
            },
            "sup": {
                "password": "123sup",
                "employee_id": "EMPS1",
                "department": "Supply"
            },
            "it": {
                "password": "123it",
                "employee_id": "EMPI1",
                "department": "IT"
            },
            "sysadmin": {
                "password": "123sys",
                "employee_id": "EMPSA1",
                "department": "SystemAdmin"
            }
        }

        self.build_login_screen()
        self.window.mainloop()

    # ---------------- LOGIN SCREEN ----------------
    def build_login_screen(self):
        frame = tk.Frame(self.window, bg="#1e1e1e")
        frame.pack(expand=True)

        tk.Label(frame, text="GB MANUFACTURING",
                 font=("Arial", 20, "bold"),
                 fg="white", bg="#1e1e1e").pack(pady=20)

        tk.Label(frame, text="Username:", fg="white", bg="#1e1e1e").pack()
        self.username_entry = tk.Entry(frame, font=("Arial", 14))
        self.username_entry.pack(pady=5)

        tk.Label(frame, text="Password:", fg="white", bg="#1e1e1e").pack()
        self.password_entry = tk.Entry(frame, font=("Arial", 14), show="*")
        self.password_entry.pack(pady=5)

        tk.Button(frame, text="Login", font=("Arial", 14),
                  width=15, bg="#3a7bd5", fg="white",
                  command=self.validate_login).pack(pady=20)

    # ---------------- LOGIN VALIDATION ----------------
    def validate_login(self):
        username = self.username_entry.get().lower()
        password = self.password_entry.get()

        if username not in self.USERS:
            messagebox.showerror("Error", "Invalid username")
            return

        user = self.USERS[username]

        if password != user["password"]:
            messagebox.showerror("Error", "Incorrect password")
            return

        # SUCCESSFUL LOGIN
        department = user["department"]
        employee_id = user["employee_id"]

        self.window.withdraw()  # hide login window

        # ---------------- ROUTE TO CORRECT MENU ----------------
        if department == "Depot":
            DepotMenu(employee_id).open_depot_menu()

        elif department == "Maintenance":
            MaintenanceMenu(employee_id).open_maintenance_menu()

        elif department == "Supply":
            SupplyMenu(employee_id).open_supply_menu()

        elif department == "IT":
            ITMenu(employee_id).open_it_menu()

        elif department == "SystemAdmin":
            SystemAdminMenu(employee_id).open_system_admin_menu()

        else:
            messagebox.showerror("Error", "Unknown department")


if __name__ == "__main__":
    MainApp()
