import customtkinter as ctk
import random

class FlashcardReviewScreen(ctk.CTkFrame):
    def __init__(self, root, manager, controller):
        super().__init__(root)

        self.manager = manager
        self.controller = controller

        # Display area
        self.card_label = ctk.CTkLabel(self, text="", wraplength=500, font=("Arial", 20))
        self.card_label.pack(pady=40)

        # Buttons
        ctk.CTkButton(self, text="Show Answer", command=self.show_answer).pack(pady=10)
        ctk.CTkButton(self, text="Next Card", command=self.next_card).pack(pady=10)
        ctk.CTkButton(self, text="Reset Review", command=self.reset_review).pack(pady=10)
        ctk.CTkButton(self, text="Shuffle Deck", command=self.shuffle_deck).pack(pady=10)
        ctk.CTkButton(self, text="Back", command=self.go_back).pack(pady=20)

        # Loads first card
        self.load_first_card()

   
    def go_back(self):
        from gui.main_menu import MainMenuScreen
        self.manager.show(MainMenuScreen, self.manager, self.controller)

   # review logic 
    def load_first_card(self):
        card = self.controller.start_review()
        if card:
            self.card_label.configure(text=card.question)
        else:
            self.card_label.configure(text="No cards in this deck yet.")

    def show_answer(self):
        if self.controller.current_card:
            self.card_label.configure(text=self.controller.show_answer())

    def next_card(self):
        card = self.controller.next_card()
        if card:
            self.card_label.configure(text=card.question)
        else:
            self.card_label.configure(text="No more cards.")

    def reset_review(self):
        self.controller.reset_review()
        self.load_first_card()

    def shuffle_deck(self):
        if self.controller.deck:
            random.shuffle(self.controller.deck.cards)
            self.controller.reset_review()
            self.load_first_card()
