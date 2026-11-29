import random
from questions import QUESTIONS


class Quiz:
    def __init__(self, questions=None, shuffle=True):
        source = QUESTIONS if questions is None else questions
        self.questions = [dict(question) for question in source]
        self.total = len(self.questions)
        self.index = 0
        self.score = 0
        self.finished = False
        self.last_correct = None
        if shuffle:
            random.shuffle(self.questions)

    def current_question(self):
        if self.is_finished():
            return None
        return self.questions[self.index]

    def progress_text(self):
        number = min(self.index + 1, self.total)
        return f"Вопрос {number} из {self.total}"

    def score_text(self):
        return f"Счёт: {self.score}"

    def check_answer(self, option_index):
        question = self.current_question()
        if question is None:
            return False
        correct = option_index == question["answer"]
        self.last_correct = correct
        if correct:
            self.score += 1
        return correct

    def correct_index(self):
        question = self.current_question()
        return -1 if question is None else question["answer"]

    def next_question(self):
        self.index += 1
        if self.index >= self.total:
            self.index = self.total
            self.finished = True

    def is_finished(self):
        return self.finished

    def percent(self):
        if self.total == 0:
            return 0
        return round(self.score * 100 / self.total)

    def verdict(self):
        percent = self.percent()
        if percent >= 90:
            return "Отлично! Ты знаешь Python на пять."
        if percent >= 60:
            return "Хорошо! Основа курса усвоена."
        return "Есть куда расти: перечитай конспект и попробуй ещё раз."

    def result_text(self):
        return f"Правильных ответов: {self.score} из {self.total}"

    def restart(self):
        self.index = 0
        self.score = 0
        self.finished = False
        self.last_correct = None
        random.shuffle(self.questions)

    def summary(self):
        return f"{self.result_text()} ({self.percent()}%) — {self.verdict()}"
