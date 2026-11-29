import datetime
import json
import os
import sys
import tkinter as tk

from quiz import Quiz

BG = "#eef2f8"
CARD = "#ffffff"
TEXT = "#1f2a37"
MUTED = "#5b6b7f"
ACCENT = "#2f6fed"
ACCENT_DARK = "#1f52c0"
OK = "#1e8e5a"
BAD = "#c0392b"

TITLE_FONT = ("Segoe UI", 20, "bold")
TEXT_FONT = ("Segoe UI", 12)
SMALL_FONT = ("Segoe UI", 10)
QUESTION_FONT = ("Segoe UI", 14, "bold")

MAX_RECORDS = 10


def data_dir():
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


LEADERBOARD_FILE = os.path.join(data_dir(), "leaderboard.json")


def load_leaderboard():
    try:
        with open(LEADERBOARD_FILE, "r", encoding="utf-8") as file:
            records = json.load(file)
    except (OSError, ValueError):
        return []
    if not isinstance(records, list):
        return []
    return [record for record in records if isinstance(record, dict)]


def save_result(name, score, total):
    records = load_leaderboard()
    records.append(
        {
            "name": str(name)[:20],
            "score": int(score),
            "total": int(total),
            "date": datetime.datetime.now().strftime("%d.%m.%Y %H:%M"),
        }
    )
    records.sort(key=lambda r: (r.get("score", 0), r.get("total", 0)), reverse=True)
    records = records[:MAX_RECORDS]
    try:
        with open(LEADERBOARD_FILE, "w", encoding="utf-8") as file:
            json.dump(records, file, ensure_ascii=False, indent=2)
    except OSError:
        pass
    return records


def leaderboard_lines(records, limit=5):
    if not records:
        return ["Пока пусто — стань первым!"]
    lines = []
    for place, record in enumerate(records[:limit], start=1):
        name = record.get("name", "Игрок")
        score = record.get("score", 0)
        total = record.get("total", 0)
        lines.append(f"{place}. {name} — {score} из {total}")
    return lines


class QuizApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Викторина по Python")
        self.ui_scale = self.winfo_fpixels("1i") / 96.0
        self.geometry(f"{self.px(660)}x{self.px(600)}")
        self.minsize(self.px(600), self.px(540))
        self.configure(bg=BG)

        self.quiz = Quiz()
        self.answered = False
        self.advance_job = None
        self.option_buttons = []
        self.name_var = tk.StringVar()

        self.start_frame = self.build_start_frame()
        self.quiz_frame = self.build_quiz_frame()
        self.result_frame = self.build_result_frame()

        self.show_start()

    def px(self, value):
        return int(value * self.ui_scale)

    def build_start_frame(self):
        frame = tk.Frame(self, bg=BG)
        card = tk.Frame(frame, bg=CARD, padx=28, pady=24)
        card.pack(expand=True, fill="both", padx=24, pady=24)

        tk.Label(card, text="Викторина по Python", font=TITLE_FONT, bg=CARD, fg=TEXT).pack(anchor="w")
        tk.Label(
            card,
            text=f"{len(self.quiz.questions)} вопросов о том, что мы прошли на курсе",
            font=TEXT_FONT,
            bg=CARD,
            fg=MUTED,
        ).pack(anchor="w", pady=(4, 18))

        tk.Label(card, text="Как тебя зовут?", font=TEXT_FONT, bg=CARD, fg=TEXT).pack(anchor="w")
        name_entry = tk.Entry(card, textvariable=self.name_var, font=TEXT_FONT, width=28)
        name_entry.pack(anchor="w", pady=(6, 4))
        name_entry.bind("<Return>", lambda event: self.start_game())

        self.start_button = tk.Button(
            card,
            text="Начать викторину",
            font=("Segoe UI", 12, "bold"),
            bg=ACCENT,
            fg="white",
            activebackground=ACCENT_DARK,
            activeforeground="white",
            relief="flat",
            padx=18,
            pady=8,
            cursor="hand2",
            command=self.start_game,
        )
        self.start_button.pack(anchor="w", pady=(14, 18))

        tk.Label(card, text="Лучшие результаты", font=("Segoe UI", 12, "bold"), bg=CARD, fg=TEXT).pack(anchor="w")
        self.start_board = tk.Label(card, text="", font=SMALL_FONT, bg=CARD, fg=MUTED, justify="left", anchor="w")
        self.start_board.pack(anchor="w", pady=(4, 0), fill="x")

        tk.Label(
            card,
            text="Правила: у вопроса четыре варианта, верный приносит 1 балл. "
            "В конце — итог и таблица рекордов.",
            font=SMALL_FONT,
            bg=CARD,
            fg=MUTED,
            wraplength=self.px(560),
            justify="left",
        ).pack(anchor="w", pady=(18, 0))
        return frame

    def build_quiz_frame(self):
        frame = tk.Frame(self, bg=BG)
        card = tk.Frame(frame, bg=CARD, padx=26, pady=22)
        card.pack(expand=True, fill="both", padx=24, pady=24)

        top = tk.Frame(card, bg=CARD)
        top.pack(fill="x")
        self.progress_label = tk.Label(top, text="", font=TEXT_FONT, bg=CARD, fg=MUTED)
        self.progress_label.pack(side="left")
        self.score_label = tk.Label(top, text="", font=("Segoe UI", 12, "bold"), bg=CARD, fg=ACCENT)
        self.score_label.pack(side="right")

        self.question_label = tk.Label(
            card, text="", font=QUESTION_FONT, bg=CARD, fg=TEXT, wraplength=self.px(560), justify="left", anchor="w"
        )
        self.question_label.pack(fill="x", pady=(16, 14))

        options = tk.Frame(card, bg=CARD)
        options.pack(fill="x")
        for i in range(4):
            button = tk.Button(
                options,
                text="",
                font=TEXT_FONT,
                bg="#f7f9fc",
                fg=TEXT,
                activebackground="#e3ebfa",
                relief="flat",
                anchor="w",
                padx=14,
                pady=8,
                cursor="hand2",
                justify="left",
                wraplength=self.px(520),
                command=lambda i=i: self.answer(i),
            )
            button.pack(fill="x", pady=4)
            self.option_buttons.append(button)

        self.feedback_label = tk.Label(
            card, text="", font=TEXT_FONT, bg=CARD, fg=OK, wraplength=self.px(560), justify="left", anchor="w"
        )
        self.feedback_label.pack(fill="x", pady=(10, 0))

        bottom = tk.Frame(card, bg=CARD)
        bottom.pack(fill="x", pady=(12, 0))
        tk.Button(
            bottom, text="В начало", font=SMALL_FONT, bg=CARD, fg=MUTED, relief="flat", cursor="hand2",
            command=self.show_start,
        ).pack(side="left")
        self.next_button = tk.Button(
            bottom,
            text="Следующий вопрос",
            font=TEXT_FONT,
            bg=ACCENT,
            fg="white",
            activebackground=ACCENT_DARK,
            activeforeground="white",
            relief="flat",
            padx=16,
            pady=6,
            cursor="hand2",
            command=self.next_question,
        )
        self.next_button.pack(side="right")
        return frame

    def build_result_frame(self):
        frame = tk.Frame(self, bg=BG)
        card = tk.Frame(frame, bg=CARD, padx=28, pady=24)
        card.pack(expand=True, fill="both", padx=24, pady=24)

        tk.Label(card, text="Итог викторины", font=TITLE_FONT, bg=CARD, fg=TEXT).pack(anchor="w")
        self.result_score_label = tk.Label(card, text="", font=("Segoe UI", 16, "bold"), bg=CARD, fg=TEXT)
        self.result_score_label.pack(anchor="w", pady=(14, 4))
        self.result_verdict_label = tk.Label(
            card, text="", font=TEXT_FONT, bg=CARD, fg=MUTED, wraplength=self.px(560), justify="left"
        )
        self.result_verdict_label.pack(anchor="w")

        tk.Label(card, text="Лучшие результаты", font=("Segoe UI", 12, "bold"), bg=CARD, fg=TEXT).pack(
            anchor="w", pady=(20, 0)
        )
        self.result_board = tk.Label(card, text="", font=SMALL_FONT, bg=CARD, fg=MUTED, justify="left", anchor="w")
        self.result_board.pack(anchor="w", pady=(4, 0), fill="x")

        buttons = tk.Frame(card, bg=CARD)
        buttons.pack(fill="x", pady=(22, 0))
        self.restart_button = tk.Button(
            buttons,
            text="Начать заново",
            font=("Segoe UI", 12, "bold"),
            bg=ACCENT,
            fg="white",
            activebackground=ACCENT_DARK,
            activeforeground="white",
            relief="flat",
            padx=18,
            pady=8,
            cursor="hand2",
            command=self.restart_game,
        )
        self.restart_button.pack(side="left")
        tk.Button(
            buttons, text="На главную", font=TEXT_FONT, bg=CARD, fg=MUTED, relief="flat", cursor="hand2",
            command=self.show_start,
        ).pack(side="left", padx=10)
        return frame

    def show_screen(self, frame):
        for other in (self.start_frame, self.quiz_frame, self.result_frame):
            other.pack_forget()
        frame.pack(fill="both", expand=True)

    def show_start(self):
        self.cancel_advance()
        self.refresh_boards()
        self.show_screen(self.start_frame)
        self.start_button.focus_set()

    def start_game(self):
        self.name_var.set(self.name_var.get().strip())
        self.quiz.restart()
        self.answered = False
        self.show_screen(self.quiz_frame)
        self.render_question()

    def restart_game(self):
        self.cancel_advance()
        self.quiz.restart()
        self.answered = False
        self.show_screen(self.quiz_frame)
        self.render_question()

    def render_question(self):
        self.cancel_advance()
        question = self.quiz.current_question()
        if question is None:
            self.show_result()
            return

        self.answered = False
        self.progress_label.config(text=self.quiz.progress_text())
        self.score_label.config(text=self.quiz.score_text())
        self.question_label.config(text=question["text"])
        self.feedback_label.config(text="", fg=MUTED)

        for button in self.option_buttons:
            button.pack_forget()

        options = question["options"]
        for i, button in enumerate(self.option_buttons):
            if i < len(options):
                button.config(text=f"{i + 1}. {options[i]}", state="normal", bg="#f7f9fc", fg=TEXT)
                button.pack(fill="x", pady=4)

    def answer(self, option_index):
        if self.answered or self.quiz.current_question() is None:
            return

        self.answered = True
        correct = self.quiz.check_answer(option_index)
        correct_index = self.quiz.correct_index()
        options = self.quiz.current_question()["options"]

        for i, button in enumerate(self.option_buttons):
            button.config(state="disabled")
            if i == correct_index:
                button.config(bg=OK, fg="white", disabledforeground="white")
            elif i == option_index:
                button.config(bg=BAD, fg="white", disabledforeground="white")
            else:
                button.config(bg="#eef2f8", fg=MUTED, disabledforeground=MUTED)

        if correct:
            self.feedback_label.config(text="Верно!", fg=OK)
        else:
            self.feedback_label.config(text=f"Неверно, правильный ответ: {options[correct_index]}", fg=BAD)

        self.score_label.config(text=self.quiz.score_text())
        self.next_button.focus_set()
        self.advance_job = self.after(1300, self.next_question)

    def next_question(self):
        self.cancel_advance()
        if not self.answered and not self.quiz.is_finished():
            return

        self.quiz.next_question()
        if self.quiz.is_finished():
            self.show_result()
        else:
            self.render_question()

    def show_result(self):
        self.cancel_advance()
        name = self.name_var.get().strip() or "Игрок"
        records = save_result(name, self.quiz.score, self.quiz.total)

        self.result_score_label.config(text=self.quiz.result_text())
        self.result_verdict_label.config(text=f"{self.quiz.percent()}% — {self.quiz.verdict()}")
        self.result_board.config(text="\n".join(leaderboard_lines(records)))
        self.refresh_boards()
        self.show_screen(self.result_frame)
        self.restart_button.focus_set()

    def refresh_boards(self):
        text = "\n".join(leaderboard_lines(load_leaderboard()))
        self.start_board.config(text=text)
        self.result_board.config(text=text)

    def cancel_advance(self):
        if self.advance_job is not None:
            try:
                self.after_cancel(self.advance_job)
            except tk.TclError:
                pass
            self.advance_job = None


def main():
    app = QuizApp()
    app.mainloop()


if __name__ == "__main__":
    main()
