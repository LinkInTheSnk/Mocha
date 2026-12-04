import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

import customtkinter as ctk
from Controller.app_controller import AppController
from screen_manager import ScreenManager
from gui.main_menu import MainMenuScreen

if __name__ == "__main__":
    
    ctk.set_appearance_mode("dark")

    # Load default theme if available
    default_theme_path = "themes/blue.json"
    if os.path.exists(default_theme_path):
        ctk.set_default_color_theme(default_theme_path)
    else:
        ctk.set_default_color_theme("blue")

    # Create main window
    root = ctk.CTk()
    root.geometry("600x500")
    root.title("Mocha")

    # Create controller + screen manager
    controller = AppController()
    manager = ScreenManager(root)

    # Start on the main menu
    manager.show(MainMenuScreen, manager, controller)

    # Run the app
    root.mainloop()
