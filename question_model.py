class Question:
    """
    Represents a single quiz question.

    Attributes:
        text (str): The question text.
        answer (str): The correct answer.
    """

    def __init__(self, q_text: str, q_answer: str) -> None:
        """
        Initialize a Question object.

        Args:
            q_text (str): The text of the question.
            q_answer (str): The correct answer to the question.
        """
        self.text = q_text
        self.answer = q_answer