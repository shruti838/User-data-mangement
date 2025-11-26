import tkinter as tk
from screen import LoginScreen, RegisterScreen, UsersListScreen
from db import create_tables

class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Styled Multi-Page App")
        self.geometry("400x500")
        self.configure(bg="white")

        create_tables()

        self.frames = {}
        container = tk.Frame(self, bg="white")
        container.pack(fill="both", expand=True)

        # Add screens
        for ScreenClass in (LoginScreen, RegisterScreen, UsersListScreen):
            screen_name = ScreenClass.__name__
            frame = ScreenClass(container, self)
            self.frames[screen_name] = frame
            frame.place(x=0, y=0, relwidth=1, relheight=1)

        self.show_frame("LoginScreen")

    def show_frame(self, name):
        frame = self.frames[name]
        frame.tkraise()

app = App()
app.mainloop()
