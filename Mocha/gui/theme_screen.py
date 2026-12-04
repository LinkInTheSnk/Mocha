import customtkinter as ctk
import os

class ThemeScreen(ctk.CTkFrame):
    def __init__(self, root, manager, controller):
        super().__init__(root)

        self.manager = manager
        self.controller = controller

        ctk.CTkLabel(self, text="Choose Theme", font=("Arial", 24)).pack(pady=20)

        # Load all JSON theme files from /themes
        try:
            theme_files = [f for f in os.listdir("themes") if f.endswith(".json")]
        except:
            theme_files = []

        if not theme_files:
            ctk.CTkLabel(self, text="No themes found").pack(pady=10)

        for theme in theme_files:
            name = theme.replace(".json", "")
            ctk.CTkButton(
                self,
                text=name,
                command=lambda t=theme: self.apply_theme(t)
            ).pack(pady=5)

        ctk.CTkButton(
            self,
            text="Back",
            command=self.go_back
        ).pack(pady=20)

    def apply_theme(self, theme_file):
        ctk.set_default_color_theme(f"themes/{theme_file}")
        self.manager.reload_current_screen()

    def go_back(self):
        self.manager.go_back()
