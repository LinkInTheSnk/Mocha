import customtkinter as ctk
import os

class ViewDecksScreen(ctk.CTkFrame):
    def __init__(self, root, manager, controller):
        super().__init__(root)

        self.manager = manager
        self.controller = controller

        title = ctk.CTkLabel(self, text="Your Decks", font=("Arial", 24))
        title.pack(pady=20)

        # Scrollable list of decks
        self.frame = ctk.CTkScrollableFrame(self, width=500, height=300)
        self.frame.pack(pady=10)

        self.load_decks()

        back_btn = ctk.CTkButton(self, text="Back", command=self.go_back)
        back_btn.pack(pady=10)

    def load_decks(self):
        # Clear old widgets
        for widget in self.frame.winfo_children():
            widget.destroy()

        os.makedirs("decks", exist_ok=True)

        for filename in os.listdir("decks"):
            if filename.endswith(".json"):
                deck_name = filename[:-5]
                path = os.path.join("decks", filename)

                btn = ctk.CTkButton(
                    self.frame,
                    text=deck_name,
                    command=lambda p=path: self.load_deck(p)
                )
                btn.pack(pady=5)

    def load_deck(self, path):
        self.controller.load_deck(path)
        from gui.main_menu import MainMenuScreen
        self.manager.show(MainMenuScreen, self.manager, self.controller)

    def go_back(self):
        from gui.main_menu import MainMenuScreen
        self.manager.show(MainMenuScreen, self.manager, self.controller)
