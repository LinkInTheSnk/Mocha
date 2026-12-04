import customtkinter as ctk

class AddCardScreen(ctk.CTkFrame):
    def __init__(self, root, manager, controller):
        super().__init__(root)

        self.manager = manager
        self.controller = controller

        title = ctk.CTkLabel(self, text="Add Card", font=("Arial", 24))
        title.pack(pady=20)

        self.q_entry = ctk.CTkEntry(self, placeholder_text="Question")
        self.q_entry.pack(pady=10)

        self.a_entry = ctk.CTkEntry(self, placeholder_text="Answer")
        self.a_entry.pack(pady=10)

        self.d_entry = ctk.CTkEntry(self, placeholder_text="Difficulty (1-5)")
        self.d_entry.pack(pady=10)

        add_btn = ctk.CTkButton(self, text="Add", command=self.add_card)
        add_btn.pack(pady=10)

        back_btn = ctk.CTkButton(self, text="Back", command=self.go_back)
        back_btn.pack(pady=10)

    def add_card(self):
        q = self.q_entry.get().strip()
        a = self.a_entry.get().strip()
        d = self.d_entry.get().strip()

        try:
            d = int(d)
        except:
            d = 1

        if q and a:
            self.controller.create_flashcard(q, a, d)

        self.go_back()

    def go_back(self):
        from gui.deck_editor import DeckEditorScreen
        self.manager.show(DeckEditorScreen, self.manager, self.controller)
