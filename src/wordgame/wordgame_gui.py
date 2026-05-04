import tkinter as tk

from wordgame import get_word_list, random_two_words, efficient_find_subwords, subwords_remaining

BG        = "#00695C"  # deep teal
BG_LIGHT  = "#00897B"  # lighter teal for listbox and entry
ACCENT    = "#80DEEA"  # aqua for buttons and correct feedback
FG        = "#FFFFFF"  # white text
FG_DARK   = "#00695C"  # dark teal for text on aqua backgrounds
FG_WRONG  = "#EF9A9A"  # soft red for wrong guesses
FG_WARN   = "#FFF176"  # yellow for duplicate/uncommon guesses
FG_MUTED  = "#B2EBF2"  # pale aqua for neutral messages


class WordGameApp:
    def __init__(self, root):
        self.root = root
        self.root.title("WordGame")
        self.root.minsize(400, 400)
        self.root.config(bg=BG)

        self.word_list = get_word_list()
        self.long_word_list = get_word_list("words_alpha.txt")

        self._new_game()
        self._build_ui()

    def _new_game(self):
        self.start_words = random_two_words(self.word_list)
        self.subwords = set(efficient_find_subwords(self.start_words, self.word_list))
        self.extra_subwords = set(efficient_find_subwords(self.start_words, self.long_word_list))
        self.subwords_found = []

    def _build_ui(self):
        self._build_header()
        self._build_word_list()
        self._build_input()

        self.feedback_var = tk.StringVar(value="Type a word and press Enter.")
        self.feedback_label = tk.Label(
            self.root, textvariable=self.feedback_var,
            font=("Helvetica", 13), bg=BG, fg=FG_MUTED,
        )
        self.feedback_label.pack(fill=tk.X, padx=16, pady=8)
        self.root.bind("<Configure>", self._on_resize)

    def _build_header(self):
        tk.Label(
            self.root,
            text=f"Find all subwords of:  {self.start_words[0]}  {self.start_words[1]}",
            font=("Helvetica", 18, "bold"),
            bg=BG, fg=FG,
        ).pack(padx=16, pady=8)

        self.remaining_var = tk.StringVar(value=self._remaining_text())
        tk.Label(
            self.root, textvariable=self.remaining_var,
            font=("Helvetica", 14), bg=BG, fg=ACCENT,
        ).pack()

        self.list_label_var = tk.StringVar(value="Words found:")
        tk.Label(
            self.root, textvariable=self.list_label_var,
            font=("Helvetica", 13), bg=BG, fg=FG,
        ).pack()

    def _build_word_list(self):
        list_frame = tk.Frame(self.root, bg=BG)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=16, pady=8)
        scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL)
        self.found_list = tk.Listbox(
            list_frame, width=30, height=10, font=("Helvetica", 14),
            yscrollcommand=scrollbar.set,
            bg=BG_LIGHT, fg=FG, selectbackground=ACCENT, selectforeground=FG_DARK,
            borderwidth=0, highlightthickness=0,
        )
        scrollbar.config(command=self.found_list.yview)
        self.found_list.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.LEFT, fill=tk.Y)

    def _build_input(self):
        input_frame = tk.Frame(self.root, bg=BG)
        input_frame.pack(padx=16, pady=8)
        self.entry = tk.Entry(
            input_frame, font=("Helvetica", 14), width=20,
            bg=BG_LIGHT, fg=FG, insertbackground=FG,
        )
        self.entry.pack(side=tk.LEFT, padx=(0, 8))
        self.entry.bind("<Return>", self._submit_guess)
        self.entry.focus()
        self.give_up_btn = tk.Button(
            input_frame, text="Give Up", font=("Helvetica", 14),
            bg=ACCENT, fg=FG_DARK, activebackground=FG, activeforeground=FG_DARK,
            relief=tk.FLAT, padx=8, command=self._give_up,
        )
        self.give_up_btn.pack(side=tk.LEFT)

    def _on_resize(self, _event):
        self.feedback_label.config(wraplength=self.root.winfo_width() - 32)

    def _remaining_text(self):
        n = len(self.subwords) - len(self.subwords_found)
        return f"{n} word{'s' if n != 1 else ''} remaining"

    def _submit_guess(self, event=None):
        guess = self.entry.get().strip().lower()
        self.entry.delete(0, tk.END)

        if not guess:
            return
        if not guess.isalpha():
            self._set_feedback("Your word must be letters only.", FG_WRONG)
            return
        if len(guess) < 3:
            self._set_feedback("Your guess is too short.", FG_WRONG)
            return

        if guess in self.subwords:
            if guess in self.subwords_found:
                self._set_feedback(f"You've already found '{guess}'.", FG_WARN)
            else:
                self.subwords_found.append(guess)
                self.found_list.insert(tk.END, guess)
                self.remaining_var.set(self._remaining_text())
                if len(self.subwords_found) == len(self.subwords):
                    self._finish(won=True)
                else:
                    self._set_feedback(f"'{guess}' is a subword!", ACCENT)
        elif guess in self.extra_subwords:
            self._set_feedback(f"'{guess}' is a valid but uncommon word — it won't count.", FG_WARN)
        else:
            self._set_feedback(f"'{guess}' is not a subword. Try again.", FG_WRONG)

    def _give_up(self):
        self._finish(won=False)

    def _finish(self, won):
        self.entry.config(state=tk.DISABLED)
        self.give_up_btn.config(state=tk.DISABLED)
        if won:
            self._set_feedback("You found all the subwords! Well done.", ACCENT)
        else:
            remaining = subwords_remaining(list(self.subwords), self.subwords_found)
            self.found_list.delete(0, tk.END)
            for word in remaining:
                self.found_list.insert(tk.END, word)
            self.list_label_var.set("Words you missed:")
            self.remaining_var.set("")
            self._set_feedback("Better luck next time.", FG_MUTED)

    def _set_feedback(self, message, color):
        self.feedback_var.set(message)
        self.feedback_label.config(fg=color)


def main():
    root = tk.Tk()
    WordGameApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
