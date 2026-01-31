from tkinter import *
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"


class QuizInterface:
    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.score = 0

        self.window = Tk()
        self.window.title("Quiz Game")
        self.window.config(pady=20, padx=20, bg=THEME_COLOR)

        self.score_label = Label(
            text=f"Score : {self.score}",
            background=THEME_COLOR,
            foreground="white",
            font=("Arial", 12, "bold")
        )
        self.score_label.grid(row=0, column=1)

        self.canvas = Canvas(height=250, width=300, bg="white")
        self.question_text = self.canvas.create_text(
            150,
            125,
            width=280,
            font=("Arial", 20, "italic")
        )
        self.canvas.grid(row=1, column=0, columnspan=2, pady=50)

        self.true_image = PhotoImage(file="images/true.png")
        self.false_image = PhotoImage(file="images/false.png")

        self.true_button = Button(
            image=self.true_image,
            highlightthickness=0,
            bg=THEME_COLOR,
            command=self.true_ans
        )
        self.true_button.grid(row=2, column=0)

        self.false_button = Button(
            image=self.false_image,
            highlightthickness=0,
            bg=THEME_COLOR,
            command=self.false_ans
        )
        self.false_button.grid(row=2, column=1)

        self.get_next_question()
        self.window.mainloop()

    def true_ans(self):
        if self.quiz.check_answer("True"):
            self.canvas.config(bg="green")
            self.score += 1
            self.score_label.config(text=f"Score : {self.score}")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000, self.get_next_question)

    def false_ans(self):
        if self.quiz.check_answer("False"):
            self.canvas.config(bg="green")
            self.score += 1
            self.score_label.config(text=f"Score : {self.score}")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000, self.get_next_question)

    def get_next_question(self):
        if self.quiz.still_has_questions():
            self.canvas.config(bg="white")
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text, text=q_text)
        else:
            self.canvas.itemconfig(self.question_text, text="You reached the question limit.")
            self.canvas.config(bg="white")
            self.true_button.config(state="disabled")
            self.false_button.config(state="disabled")
            self.window.after(2000, self.window.destroy)