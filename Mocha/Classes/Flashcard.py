from .CardBase import CardBase


#normal flashcard with difficulty system (might work)
class Flashcard(CardBase):

    def __init__(self, question: str, answer: str, difficulty: int = 1):
        super().__init__(question, answer)
        self.difficulty = difficulty
    
    #sets difficulty, value from 1 to 5 + checks if it is correct
    def set_difficulty(self, level: int):
        if level < 1 or level > 5:
            raise ValueError("( ,,⩌'︿'⩌,,) difficulty must be between 1 and 5")
        self.difficulty = level 

    #writes the difficulty to a dictionary 
    def to_dict(self) -> dict:
        base = super().to_dict()
        base["difficulty"] = self.difficulty
        return base
    
    #converts the data to a JSON file 
    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            question=data["question"],
            answer=data["answer"],
            difficulty=data.get("difficulty", 1),
        )
