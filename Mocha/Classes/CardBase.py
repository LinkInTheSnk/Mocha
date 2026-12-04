class CardBase:
    #Parent class for all flashcard types

    def __init__(self, question: str, answer: str):
        self.question = question
        self.answer = answer

    def edit_question(self, new_question: str):
        if not new_question.strip():
            raise ValueError("Question cannot be empty.")
        self.question = new_question

    def edit_answer(self, new_answer: str):
        if not new_answer.strip():
            raise ValueError("Answer cannot be empty.")
        self.answer = new_answer

    def to_dict(self):
        return {
            "type": self.__class__.__name__,  # used by Deck.load() to detect card type
            "question": self.question,
            "answer": self.answer
        }

    @classmethod
    def from_dict(cls, data):
        # base loader for simple cards-> subclasses override as needed
        return cls(data["question"], data["answer"])
