import customtkinter as ctk

class MainMenuScreen(ctk.CTkFrame):
    def __init__(self, root, manager, controller):
        super().__init__(root)

        self.manager = manager
        self.controller = controller

        title = ctk.CTkLabel(self, text="Mocha Flashcards", font=("Arial", 28))
        title.pack(pady=40)

        ctk.CTkButton(self, text="Create Deck", command=self.open_create).pack(pady=10)
        ctk.CTkButton(self, text="View Decks", command=self.open_view).pack(pady=10)
        ctk.CTkButton(self, text="Review Current Deck", command=self.open_review).pack(pady=10)
        ctk.CTkButton(self, text="Edit Current Deck", command=self.open_editor).pack(pady=10)
        ctk.CTkButton(self, text="Save Current Deck", command=self.save_deck).pack(pady=10)
        ctk.CTkButton(self, text="Rename Current Deck", command=self.rename_deck_popup).pack(pady=10)
        ctk.CTkButton(self, text="Themes", command=self.open_themes).pack(pady=10)
        ctk.CTkButton(
            self,
            text="Delete Current Deck",
            fg_color="red",
            hover_color="#8b0000",
            command=self.delete_deck
        ).pack(pady=10)

  #Navigation

    def open_create(self):
        from gui.create_deck import CreateDeckScreen
        self.manager.show(CreateDeckScreen, self.manager, self.controller)

    def open_view(self):
        from gui.view_decks import ViewDecksScreen
        self.manager.show(ViewDecksScreen, self.manager, self.controller)

    def open_review(self):
        from gui.review_screen import FlashcardReviewScreen
        self.manager.show(FlashcardReviewScreen, self.manager, self.controller)

    def open_editor(self):
        from gui.deck_editor import DeckEditorScreen
        self.manager.show(DeckEditorScreen, self.manager, self.controller)

    def open_themes(self):
        from gui.theme_screen import ThemeScreen
        self.manager.show(ThemeScreen, self.manager, self.controller)



 #Deck management (hopefully works)

    def save_deck(self):
        if not self.controller.deck:
            return

        import os
        os.makedirs("decks", exist_ok=True)
        path = f"decks/{self.controller.deck.name}.json"
        self.controller.save_deck(path)

    def rename_deck_popup(self):
        if not self.controller.deck:
            return

        popup = ctk.CTkToplevel(self)
        popup.title("Rename Deck")
        popup.geometry("300x150")

        entry = ctk.CTkEntry(popup, placeholder_text="New deck name")
        entry.pack(pady=20)

        def confirm():
            new_name = entry.get().strip()
            if new_name:
                self.controller.rename_deck(new_name)
            popup.destroy()

        ctk.CTkButton(popup, text="Rename", command=confirm).pack(pady=10)

    def delete_deck(self):
        if not self.controller.deck:
            return

        import os
        path = f"decks/{self.controller.deck.name}.json"
        if os.path.exists(path):
            os.remove(path)

        self.controller.deck = None
        self.controller.current_card = None
