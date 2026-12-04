from typing import List
import json
import os

from .Flashcard import Flashcard
from .TaggableFlashcard import TaggableFlashcard

card_types = {
    "Flashcard": Flashcard,
    "TaggableFlashcard": TaggableFlashcard,
}

# contains a list of cards and manages the review order
class Deck:

    def __init__(self, name: str):
        self.name = name
        self.cards: List[Flashcard] = []
        self.index = 0

    # adds cards to the deck
    def add_card(self, card):
        self.cards.append(card)

    # removes cards from the deck    
    def remove_card(self, card):
        self.cards.remove(card)

    # cycles through the cards in the deck
    def get_next_card(self):
        if not self.cards:
            return None
        card = self.cards[self.index]
        self.index = (self.index + 1) % len(self.cards)
        return card

    # fetches the deck info
    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "cards": [card.to_dict() for card in self.cards]
        }

    @classmethod
    def from_dict(cls, data: dict):
        deck = cls(data["name"])

        for card_data in data["cards"]:
            card_type_name = card_data.get("type")
            card_class = card_types.get(card_type_name)

            if card_class:
                deck.add_card(card_class.from_dict(card_data))
            else:
                deck.add_card(Flashcard.from_dict(card_data))

        return deck

    # ---------------- SAVE / LOAD ---------------- #

    def save(self, path: str):
        """Save the deck as JSON to the given path."""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, indent=4)

    @classmethod
    def load(cls, path: str):
        """Load a deck from a JSON file."""
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return cls.from_dict(data)
