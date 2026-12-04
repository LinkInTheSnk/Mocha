from .CardBase import CardBase

#flashcard that allows for tags/ categories - might combine with "regular flashcards?"
class TaggableFlashcard(CardBase):

    def __init__(self, question: str, answer: str, tags=None, difficulty="medium"):
        super().__init__(question, answer)
        self.tags = tags or []  # dont know if this is the best way (might work)
        self.difficulty = difficulty  # added so it matches Flashcard behaviour

    def add_tag(self, tag: str):
        if tag not in self.tags:
            self.tags.append(tag)

    def remove_tag(self, tag: str):
        if tag in self.tags:
            self.tags.remove(tag)

    def to_dict(self) -> dict:
        base = super().to_dict()
        base["tags"] = self.tags
        base["difficulty"] = self.difficulty  # include difficulty in save data
        base["type"] = "TaggableFlashcard"    # ensures Deck.load() knows what