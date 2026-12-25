
import tkinter as tk
import random

# ---------------- GAME DATA ----------------

CATEGORIES = {
    "Countries": ["pakistan", "canada", "brazil", "japan", "turkey"],
    "Fruits": ["apple", "mango", "banana", "orange", "grapes"],
    "Animals": ["elephant", "tiger", "rabbit", "monkey", "giraffe"],
    "Technology": ["computer", "keyboard", "internet", "software", "python"],
    "Sports": ["cricket", "football", "tennis", "hockey", "badminton"]
}

BG = "#101827"
CARD = "#1E293B"
ACCENT = "#38BDF8"
WHITE = "#F8FAFC"
GREEN = "#22C55E"
RED = "#EF4444"
YELLOW = "#FACC15"


class HangmanGame:

    def __init__(self, root):
        self.root = root
        self.root.title("Hangman Challenge")
        self.root.geometry("900x700")
        self.root.minsize(750, 620)
        self.root.configure(bg=BG)

        self.word = ""
        self.category = ""
        self.guessed = []
        self.wrong = 0
        self.max_attempts = 6
        self.game_over = False

        self.show_categories()

    # ---------------- CLEAR SCREEN ----------------

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # ---------------- CATEGORY SCREEN ----------------

    def show_categories(self):
        self.clear_screen()

        tk.Label(
            self.root,
            text="HANGMAN CHALLENGE",
            font=("Arial", 28, "bold"),
            bg=BG,
            fg=ACCENT
        ).pack(pady=(35, 8))

        tk.Label(
            self.root,
            text="Guess the word. Test your knowledge!",
            font=("Arial", 13),
            bg=BG,
            fg=WHITE
        ).pack(pady=5)

        tk.Label(
            self.root,
            text="Choose Your Favourite Category",
            font=("Arial", 18, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(pady=25)

        card_frame = tk.Frame(self.root, bg=BG)
        card_frame.pack()

        category_info = [
            ("Countries", "Explore the world"),
            ("Fruits", "Guess tasty fruits"),
            ("Animals", "Discover animals"),
            ("Technology", "Test your tech knowledge"),
            ("Sports", "Guess sports names")
        ]

        for index, (name, description) in enumerate(category_info):
            row = index // 2
            col = index % 2

            card = tk.Frame(
                card_frame,
                bg=CARD,
                padx=20,
                pady=15,
                highlightbackground="#334155",
                highlightthickness=1
            )
            card.grid(row=row, column=col, padx=12, pady=10, sticky="nsew")

            tk.Label(
                card,
                text=name,
                font=("Arial", 16, "bold"),
                bg=CARD,
                fg=ACCENT
            ).pack(pady=5)

            tk.Label(
                card,
                text=description,
                font=("Arial", 10),
                bg=CARD,
                fg=WHITE
            ).pack(pady=5)

            tk.Button(
                card,
                text="SELECT",
                font=("Arial", 10, "bold"),
                bg=ACCENT,
                fg=BG,
                activebackground=GREEN,
                relief="flat",
                cursor="hand2",
                width=15,
                command=lambda c=name: self.start_game(c)
            ).pack(pady=8)

        tk.Label(
            self.root,
            text="Believe in yourself. You can do it!",
            font=("Arial", 12, "italic"),
            bg=BG,
            fg=GREEN
        ).pack(pady=25)

    # ---------------- START GAME ----------------

    def start_game(self, category):
        self.category = category
        self.word = random.choice(CATEGORIES[category])
        self.guessed = []
        self.wrong = 0
        self.game_over = False

        self.show_game()

    # ---------------- GAME SCREEN ----------------

    def show_game(self):
        self.clear_screen()

        tk.Label(
            self.root,
            text="HANGMAN CHALLENGE",
            font=("Arial", 24, "bold"),
            bg=BG,
            fg=ACCENT
        ).pack(pady=12)

        tk.Label(
            self.root,
            text="Category: " + self.category,
            font=("Arial", 14, "bold"),
            bg=BG,
            fg=WHITE
        ).pack(pady=5)

        self.message = tk.Label(
            self.root,
            text="Let's start! Make your first guess.",
            font=("Arial", 12),
            bg=BG,
            fg=GREEN
        )
        self.message.pack(pady=8)

        middle = tk.Frame(self.root, bg=BG)
        middle.pack(pady=10)

        self.canvas = tk.Canvas(
            middle,
            width=300,
            height=260,
            bg=CARD,
            highlightthickness=0
        )
        self.canvas.grid(row=0, column=0, padx=15)

        info = tk.Frame(middle, bg=BG)
        info.grid(row=0, column=1, padx=20)

        tk.Label(
            info,
            text="GUESS THE WORD",
            font=("Arial", 15, "bold"),
            bg=BG,
            fg=ACCENT
        ).pack(pady=10)

        self.word_label = tk.Label(
            info,
            text="",
            font=("Courier New", 23, "bold"),
            bg=BG,
            fg=WHITE
        )
        self.word_label.pack(pady=15)

        self.attempt_label = tk.Label(
            info,
            text="Wrong Attempts: 0 / 6",
            font=("Arial", 12),
            bg=BG,
            fg=YELLOW
        )
        self.attempt_label.pack(pady=10)

        self.keyboard = tk.Frame(self.root, bg=BG)
        self.keyboard.pack(pady=10)

        self.letter_buttons = {}

        letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        for index, letter in enumerate(letters):
            row = index // 9
            col = index % 9

            button = tk.Button(
                self.keyboard,
                text=letter,
                width=5,
                font=("Arial", 10, "bold"),
                bg=CARD,
                fg=WHITE,
                activebackground=ACCENT,
                relief="flat",
                cursor="hand2",
                command=lambda l=letter.lower(): self.guess_letter(l)
            )

            button.grid(row=row, column=col, padx=3, pady=4)
            self.letter_buttons[letter.lower()] = button

        self.action_frame = tk.Frame(self.root, bg=BG)
        self.action_frame.pack(pady=12)

        self.update_word()
        self.draw_hangman()

    # ---------------- DISPLAY WORD ----------------

    def update_word(self):
        display = " ".join(
            letter.upper() if letter in self.guessed else "_"
            for letter in self.word
        )
        self.word_label.config(text=display)

    # ---------------- HANGMAN DRAWING ----------------

    def draw_hangman(self):
        self.canvas.delete("all")

        # Gallows
        self.canvas.create_line(
            35, 235, 265, 235,
            fill=WHITE, width=4
        )

        self.canvas.create_line(
            85, 235, 85, 25,
            fill=WHITE, width=4
        )

        self.canvas.create_line(
            85, 25, 205, 25,
            fill=WHITE, width=4
        )

        self.canvas.create_line(
            205, 25, 205, 55,
            fill=WHITE, width=4
        )

        if self.wrong >= 1:
            self.canvas.create_oval(
                180, 55, 230, 105,
                outline=YELLOW, width=3
            )

        if self.wrong >= 2:
            self.canvas.create_line(
                205, 105, 205, 165,
                fill=RED, width=3
            )

        if self.wrong >= 3:
            self.canvas.create_line(
                205, 120, 170, 145,
                fill=RED, width=3
            )

        if self.wrong >= 4:
            self.canvas.create_line(
                205, 120, 240, 145,
                fill=RED, width=3
            )

        if self.wrong >= 5:
            self.canvas.create_line(
                205, 165, 175, 205,
                fill=RED, width=3
            )

        if self.wrong >= 6:
            self.canvas.create_line(
                205, 165, 235, 205,
                fill=RED, width=3
            )

    # ---------------- GUESS LETTER ----------------

    def guess_letter(self, letter):
        if self.game_over:
            return

        button = self.letter_buttons[letter]
        button.config(state="disabled")

        self.guessed.append(letter)

        if letter in self.word:
            button.config(bg=GREEN, fg=WHITE)

            self.message.config(
                text="Excellent! You are doing great!",
                fg=GREEN
            )

            self.update_word()

            if all(l in self.guessed for l in self.word):
                self.finish_game(True)

        else:
            button.config(bg=RED, fg=WHITE)
            self.wrong += 1

            self.attempt_label.config(
                text=f"Wrong Attempts: {self.wrong} / 6"
            )

            self.draw_hangman()

            remaining = self.max_attempts - self.wrong

            if remaining == 0:
                self.finish_game(False)
            elif remaining <= 2:
                self.message.config(
                    text="Stay focused! You can still win!",
                    fg=YELLOW
                )
            else:
                self.message.config(
                    text="Don't worry! Keep trying!",
                    fg=WHITE
                )

    # ---------------- WIN / LOSE ----------------

    def finish_game(self, won):
        self.game_over = True

        for button in self.letter_buttons.values():
            button.config(state="disabled")

        if won:
            self.message.config(
                text="CONGRATULATIONS! YOU WON!",
                fg=GREEN
            )

            if self.wrong == 0:
                extra = "Perfect game! You are a Hangman Champion!"
            elif self.wrong <= 2:
                extra = "Outstanding! Your guessing skills are amazing!"
            else:
                extra = "Well done! You never gave up!"

        else:
            self.message.config(
                text="GAME OVER! The word was " + self.word.upper(),
                fg=RED
            )
            extra = "Don't give up! Every attempt makes you better."

        tk.Label(
            self.action_frame,
            text=extra,
            font=("Arial", 11, "bold"),
            bg=BG,
            fg=YELLOW,
            wraplength=650
        ).pack(pady=8)

        tk.Button(
            self.action_frame,
            text="CONTINUE PLAYING",
            font=("Arial", 11, "bold"),
            bg=GREEN,
            fg=WHITE,
            width=20,
            relief="flat",
            cursor="hand2",
            command=self.show_categories
        ).pack(side="left", padx=10)

        tk.Button(
            self.action_frame,
            text="EXIT GAME",
            font=("Arial", 11, "bold"),
            bg=RED,
            fg=WHITE,
            width=15,
            relief="flat",
            cursor="hand2",
            command=self.root.destroy
        ).pack(side="left", padx=10)


# ---------------- MAIN PROGRAM ----------------

if __name__ == "__main__":
    window = tk.Tk()
    game = HangmanGame(window)
    window.mainloop()
