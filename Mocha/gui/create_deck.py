import customtkinter as ctk

class CreateDeckScreen(ctk.CTkFrame):
    def __init__(self, root, manager, controller):
        super().__init__(root)

        self.manager = manager
        self.controller = controller

        title = ctk.CTkLabel(self, text="Create New Deck", font=("Arial", 24))
        title.pack(pady=20)

        self.entry = ctk.CTkEntry(self, placeholder_text="Deck name")
        self.entry.pack(pady=10)

        create_btn = ctk.CTkButton(self, text="Create", command=self.create_deck)
        create_btn.pack(pady=10)

        back_btn = ctk.CTkButton(self, text="Back", command=self.go_back)
        back_btn.pack(pady=10)

    def create_deck(self):
        name = self.entry.get().strip()
        if name:
            self.controller.create_new_deck(name)
            self.go_back()

    def go_back(self):
        # Local import to avoid circular imports
        from gui.main_menu import MainMenuScreen
        self.manager.show(MainMenuScreen, self.manager, self.controller)
