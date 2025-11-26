import tkinter as tk
from db import add_user, verify_user, get_all_users, search_users



# Helper function to create styled buttons

def styled_button(parent, text, command):
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg="#0078FF",
        fg="white",
        activebackground="#005FCC",
        activeforeground="white",
        font=("Arial", 12),
        padx=10,
        pady=5,
        bd=0,
        relief="flat",
        cursor="hand2"
    )



# LOGIN SCREEN

class LoginScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="white")

        self.controller = controller

        card = tk.Frame(self, bg="white", highlightbackground="#DDDDDD", highlightthickness=2)
        card.place(relx=0.5, rely=0.5, anchor="center", width=320, height=360)

        tk.Label(card, text="LOGIN", font=("Arial", 18, "bold"), bg="white").pack(pady=20)

        tk.Label(card, text="Email:", bg="white", anchor="w", font=("Arial", 11)).pack(fill="x", padx=20)
        self.email_entry = tk.Entry(card, width=25, font=("Arial", 11))
        self.email_entry.pack(pady=(2, 10))

        tk.Label(card, text="Password:", bg="white", anchor="w", font=("Arial", 11)).pack(fill="x", padx=20)
        self.password_entry = tk.Entry(card, width=25, font=("Arial", 11), show="*")
        self.password_entry.pack(pady=(2, 20))

        self.message_label = tk.Label(card, text="", fg="red", bg="white", font=("Arial", 10))
        self.message_label.pack()

        styled_button(card, "Login", self.attempt_login).pack(pady=10)

        tk.Button(card, text="Create new account", bg="white", fg="#0078FF",
                  font=("Arial", 10), bd=0,
                  command=lambda: controller.show_frame("RegisterScreen")).pack(pady=5)

        tk.Button(card, text="View All Users", bg="white", fg="#0078FF",
                  font=("Arial", 10), bd=0,
                  command=lambda: controller.show_frame("UsersListScreen")).pack(pady=5)

        self.email_entry.focus()

    def attempt_login(self):
        email = self.email_entry.get()
        password = self.password_entry.get()

        user = verify_user(email, password)

        if user:
            self.message_label.config(text="Login successful!", fg="green")
        else:
            self.message_label.config(text="Incorrect email or password", fg="red")

# REGISTER SCREEN

class RegisterScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="white")

        self.controller = controller

        card = tk.Frame(self, bg="white", highlightbackground="#DDDDDD", highlightthickness=2)
        card.place(relx=0.5, rely=0.5, anchor="center", width=350, height=550)

        tk.Label(card, text="REGISTER", font=("Arial", 18, "bold"), bg="white").pack(pady=10)

        tk.Label(card, text="Name:", bg="white", anchor="w", font=("Arial", 11)).pack(fill="x", padx=20)
        self.name_entry = tk.Entry(card, width=30, font=("Arial", 11))
        self.name_entry.pack(pady=3)

        tk.Label(card, text="Email:", bg="white", anchor="w", font=("Arial", 11)).pack(fill="x", padx=20)
        self.email_entry = tk.Entry(card, width=30, font=("Arial", 11))
        self.email_entry.pack(pady=3)

        tk.Label(card, text="Password:", bg="white", anchor="w", font=("Arial", 11)).pack(fill="x", padx=20)
        self.password_entry = tk.Entry(card, width=30, font=("Arial", 11), show="*")
        self.password_entry.pack(pady=3)

        tk.Label(card, text="Role:", bg="white", anchor="w", font=("Arial", 11)).pack(fill="x", padx=20)
        self.role_var = tk.StringVar()
        self.role_var.set("Staff")
        tk.OptionMenu(card, self.role_var, "Admin", "Staff").pack(pady=3)

        tk.Label(card, text="Phone:", bg="white", anchor="w", font=("Arial", 11)).pack(fill="x", padx=20)
        self.phone_entry = tk.Entry(card, width=30, font=("Arial", 11))
        self.phone_entry.pack(pady=3)

        tk.Label(card, text="City:", bg="white", anchor="w", font=("Arial", 11)).pack(fill="x", padx=20)
        self.city_entry = tk.Entry(card, width=30, font=("Arial", 11))
        self.city_entry.pack(pady=3)

        tk.Label(card, text="Country:", bg="white", anchor="w", font=("Arial", 11)).pack(fill="x", padx=20)
        self.country_entry = tk.Entry(card, width=30, font=("Arial", 11))
        self.country_entry.pack(pady=3)

        self.message_label = tk.Label(card, text="", fg="red", bg="white", font=("Arial", 10))
        self.message_label.pack(pady=5)

        styled_button(card, "Create Account", self.create_account).pack(pady=10)

        tk.Button(card, text="Back to Login", bg="white", fg="#0078FF",
                  font=("Arial", 10), bd=0,
                  command=lambda: controller.show_frame("LoginScreen")).pack(pady=5)

        tk.Button(card, text="View All Users", bg="white", fg="#0078FF",
                  font=("Arial", 10), bd=0,
                  command=lambda: controller.show_frame("UsersListScreen")).pack(pady=5)

    def create_account(self):
        name = self.name_entry.get()
        email = self.email_entry.get()
        password = self.password_entry.get()
        role = self.role_var.get()
        phone = self.phone_entry.get()
        city = self.city_entry.get()
        country = self.country_entry.get()

        if len(name) < 3 or len(password) < 3:
            self.message_label.config(text="Fill all fields correctly!", fg="red")
            return

        success = add_user(name, email, password, role, phone, city, country)

        if success:
            self.message_label.config(text="Account created!", fg="green")
        else:
            self.message_label.config(text="Email already exists!", fg="red")

# USERS LIST SCREEN

class UsersListScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="white")
        
        self.controller = controller
        
        tk.Label(self, text="REGISTERED USERS", font=("Arial", 18, "bold"), bg="white").pack(pady=20)
        
        # Table container
        self.table_frame = tk.Frame(self, bg="white")
        self.table_frame.pack(pady=10)
        
        # Back button
        tk.Button(
            self, 
            text="Back",
            font=("Arial", 12),
            bg="#0078FF",
            fg="white",
            padx=10,
            pady=5,
            bd=0,
            cursor="hand2",
            command=lambda: controller.show_frame("LoginScreen")
        ).pack(pady=10)
        
        # Load table
        self.load_table()

    def load_table(self):
        # Clear previous table
        for widget in self.table_frame.winfo_children():
            widget.destroy()
        
        # Table Header
        tk.Label(self.table_frame, text="ID", font=("Arial", 12, "bold"), width=10, bg="white").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(self.table_frame, text="name", font=("Arial", 12, "bold"), width=20, bg="white").grid(row=0, column=1, padx=5, pady=5)
        

        # Table rows
        users = get_all_users()
        
        if not users:
            tk.Label(self.table_frame, text="No users found", fg="red", bg="white", font=("Arial", 12)).grid(row=1, column=0, columnspan=2, pady=10)
            return
        
        for i, user in enumerate(users, start=1):
            tk.Label(self.table_frame, text=user[0], bg="white", font=("Arial", 11)).grid(row=i, column=0, padx=5, pady=3)
            tk.Label(self.table_frame, text=user[1], bg="white", font=("Arial", 11)).grid(row=i, column=1, padx=5, pady=3)


class UsersListScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="white")
        
        self.controller = controller
        
        tk.Label(self, text="REGISTERED USERS", font=("Arial", 18, "bold"), bg="white").pack(pady=20)

        # SEARCH BAR
    
        search_frame = tk.Frame(self, bg="white")
        search_frame.pack(pady=5)

        tk.Label(search_frame, text="Search:", font=("Arial", 11), bg="white").pack(side="left", padx=5)

        self.search_entry = tk.Entry(search_frame, width=25, font=("Arial", 11))
        self.search_entry.pack(side="left")

        tk.Button(
            search_frame, 
            text="Search",
            bg="#0078FF", fg="white",
            font=("Arial", 10),
            padx=8, pady=3,
            bd=0, cursor="hand2",
            command=self.search_users_action
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame, 
            text="Show All",
            bg="#555555", fg="white",
            font=("Arial", 10),
            padx=8, pady=3,
            bd=0, cursor="hand2",
            command=self.show_all_users
        ).pack(side="left", padx=5)

        # Table container
        self.table_frame = tk.Frame(self, bg="white")
        self.table_frame.pack(pady=10)

        # Back button
        tk.Button(
            self, 
            text="Back",
            font=("Arial", 12),
            bg="#0078FF",
            fg="white",
            padx=10,
            pady=5,
            bd=0,
            cursor="hand2",
            command=lambda: controller.show_frame("LoginScreen")
        ).pack(pady=10)
        
        # Load full table initially
        self.load_table(get_all_users())


    # SEARCH ACTION

    def search_users_action(self):
        keyword = self.search_entry.get().strip()

        if keyword == "":
            self.load_table(get_all_users())
        else:
            results = search_users(keyword)
            self.load_table(results)

    def show_all_users(self):
        self.search_entry.delete(0, tk.END)
        self.load_table(get_all_users())


    # LOAD TABLE

    def load_table(self, users):
        for widget in self.table_frame.winfo_children():
            widget.destroy()

        # Table Header
        tk.Label(self.table_frame, text="ID", font=("Arial", 12, "bold"), width=6, bg="white").grid(row=0, column=0, padx=5, pady=5)
        tk.Label(self.table_frame, text="Name", font=("Arial", 12, "bold"), width=15, bg="white").grid(row=0, column=1, padx=5, pady=5)
        tk.Label(self.table_frame, text="Email", font=("Arial", 12, "bold"), width=20, bg="white").grid(row=0, column=2, padx=5, pady=5)

        if not users:
            tk.Label(self.table_frame, text="No users found", fg="red", bg="white", font=("Arial", 12)).grid(
                row=1, column=0, columnspan=3, pady=10
            )
            return

        # Fill rows
        for i, user in enumerate(users, start=1):
            tk.Label(self.table_frame, text=user[0], bg="white", font=("Arial", 11)).grid(row=i, column=0, padx=5, pady=3)
            tk.Label(self.table_frame, text=user[1], bg="white", font=("Arial", 11)).grid(row=i, column=1, padx=5, pady=3)
            tk.Label(self.table_frame, text=user[2], bg="white", font=("Arial", 11)).grid(row=i, column=2, padx=5, pady=3)

          