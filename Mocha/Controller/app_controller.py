
from Classes.Deck import Deck
from Classes.Flashcard import Flashcard
from Classes.TaggableFlashcard import TaggableFlashcard


# bridge layer between gui + backend
class AppController:

    def __init__(self):
        self.deck = Deck("Demo Deck")

        # Flashcard requires difficulty  give it a default value
        # difficulty is an int (1–5)
        self.deck.add_card(Flashcard("i use ___ btw ", "arch", difficulty=1))

        # TaggableFlashcard inherits from Flashcard also needs difficulty?
        self.deck.add_card(TaggableFlashcard("capital of japan", "tokyo", tags=["geography"], difficulty=1))

        self.current_card = None

    def start_review(self):
        self.current_card = self.deck.get_next_card()
        return self.current_card
    
    def show_answer(self):
        return self.current_card.answer

    def next_card(self):
        self.current_card = self.deck.get_next_card()
        return self.current_card

    

    # saves the current deck to a JSON file
    def save_deck(self, path: str):
        self.deck.save(path)

    # loads a deck from a JSON file and replaces the current one
    def load_deck(self, path: str):
        self.deck = Deck.load(path)
        self.current_card = None  # reset review state

    # creates a normal flashcard and adds it to the deck
    def create_flashcard(self, question: str, answer: str, difficulty: int = 1):
        card = Flashcard(question, answer, difficulty)
        self.deck.add_card(card)
        return card

    # creates a taggable flashcard and adds it to the deck
    def create_taggable_flashcard(self, question: str, answer: str, tags=None, difficulty: int = 1):
        card = TaggableFlashcard(question, answer, tags, difficulty)
        self.deck.add_card(card)
        return card

        # removes a card from the deck
    def delete_card(self, card):
        self.deck.remove_card(card)

        # edits an existing card
    def edit_card(self, card, new_question=None, new_answer=None, new_difficulty=None, new_tags=None):
        if new_question is not None:
            card.edit_question(new_question)

        if new_answer is not None:
            card.edit_answer(new_answer)

        if new_difficulty is not None:
            card.set_difficulty(new_difficulty)

        if new_tags is not None and hasattr(card, "tags"):
            card.tags = new_tags  # replace entire tag list

        # creates a brand new empty deck
    def create_new_deck(self, name: str):
        self.deck = Deck(name)
        self.current_card = None

        # renames the current deck
    def rename_deck(self, new_name: str):
        self.deck.name = new_name

        # resets the deck index to start review from the beginning
    def reset_review(self):
        self.deck.index = 0
        self.current_card = None

