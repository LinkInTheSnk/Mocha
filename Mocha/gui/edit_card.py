import customtkinter as ctk

class EditCardScreen(ctk.CTkFrame):
    def __init__(self, root, manager, controller, card):
        super().__init__(root)

        self.manager = manager
        self.controller = controller
        self.card = card

        title = ctk.CTkLabel(self, text="Edit Card", font=("Arial", 24))
        title.pack(pady=20)

        # Question field
        self.q_entry = ctk.CTkEntry(self)
        self.q_entry.insert(0, card.question)
        self.q_entry.pack(pady=10)

        # Answer field
        self.a_entry = ctk.CTkEntry(self)
        self.a_entry.insert(0, card.answer)
        self.a_entry.pack(pady=10)

        # Difficulty field
        self.d_entry = ctk.CTkEntry(self)
        self.d_entry.insert(0, str(card.difficulty))
        self.d_entry.pack(pady=10)

        # Save button
        save_btn = ctk.CTkButton(self, text="Save", command=self.save_card)
        save_btn.pack(pady=10)

        # Back button
        back_btn = ctk.CTkButton(self, text="Back", command=self.go_back)
        back_btn.pack(pady=10)

    def save_card(self):
        q = self.q_entry.get().strip()
        a = self.a_entry.get().strip()
        d = self.d_entry.get().strip()

        try:
            d = int(d)
        except:
            d = 1

        self.controller.edit_card(self.card, q, a, d)
        self.go_back()

    def go_back(self):
        
        from gui.deck_editor import DeckEditorScreen
        self.manager.show(DeckEditorScreen, self.manager, self.controller)
