import customtkinter as ctk

class DeckEditorScreen(ctk.CTkFrame):
    def __init__(self, root, manager, controller):
        super().__init__(root)

        self.manager = manager
        self.controller = controller

        title = ctk.CTkLabel(self, text="Edit Deck", font=("Arial", 24))
        title.pack(pady=20)

        # Scrollable list of cards
        self.frame = ctk.CTkScrollableFrame(self, width=500, height=300)
        self.frame.pack(pady=10)

        self.load_cards()

        add_btn = ctk.CTkButton(self, text="Add Card", command=self.open_add_card)
        add_btn.pack(pady=10)

        back_btn = ctk.CTkButton(self, text="Back", command=self.go_back)
        back_btn.pack(pady=10)

    def load_cards(self):
        # Clear old widgets
        for widget in self.frame.winfo_children():
            widget.destroy()

        if not self.controller.deck:
            return

        # Create a row for each card
        for card in self.controller.deck.cards:
            row = ctk.CTkFrame(self.frame)
            row.pack(fill="x", pady=5)

            label = ctk.CTkLabel(row, text=card.question, anchor="w")
            label.pack(side="left", padx=10)

            edit_btn = ctk.CTkButton(
                row,
                text="Edit",
                width=80,
                command=lambda c=card: self.open_edit_card(c)
            )
            edit_btn.pack(side="right", padx=5)

            delete_btn = ctk.CTkButton(
                row,
                text="Delete",
                width=80,
                fg_color="red",
                hover_color="#8b0000",
                command=lambda c=card: self.delete_card(c)
            )
            delete_btn.pack(side="right", padx=5)

    def delete_card(self, card):
        self.controller.delete_card(card)
        self.load_cards()

    def open_add_card(self):
        
        from gui.add_card import AddCardScreen
        self.manager.show(AddCardScreen, self.manager, self.controller)

    def open_edit_card(self, card):
       
        from gui.edit_card import EditCardScreen
        self.manager.show(EditCardScreen, self.manager, self.controller, card)

    def go_back(self):
       
        from gui.main_menu import MainMenuScreen
        self.manager.show(MainMenuScreen, self.manager, self.controller)
