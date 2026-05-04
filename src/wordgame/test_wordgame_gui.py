import unittest
import tkinter as tk

from wordgame_gui import WordGameApp, ACCENT, FG_WRONG, FG_WARN


class TestWordGameApp(unittest.TestCase):

    def setUp(self):
        self.root = tk.Tk()
        self.root.withdraw()  # hide the window during tests
        self.app = WordGameApp(self.root)
        # Fix game state for deterministic tests
        self.app.subwords = {"ate", "eat", "tea"}
        self.app.extra_subwords = {"eta"}
        self.app.subwords_found = []
        self.app.found_list.delete(0, tk.END)

    def tearDown(self):
        self.root.destroy()

    def _guess(self, word):
        self.app.entry.insert(0, word)
        self.app._submit_guess()

    def test_remaining_text_all_remaining(self):
        self.assertEqual(self.app._remaining_text(), "3 words remaining")

    def test_remaining_text_some_found(self):
        self.app.subwords_found = ["ate"]
        self.assertEqual(self.app._remaining_text(), "2 words remaining")

    def test_remaining_text_singular(self):
        self.app.subwords_found = ["ate", "eat"]
        self.assertEqual(self.app._remaining_text(), "1 word remaining")

    def test_submit_non_alpha(self):
        self._guess("123")
        self.assertEqual(self.app.feedback_label.cget("fg"), FG_WRONG)

    def test_submit_too_short(self):
        self._guess("at")
        self.assertEqual(self.app.feedback_label.cget("fg"), FG_WRONG)

    def test_submit_valid_subword(self):
        self._guess("eat")
        self.assertIn("eat", self.app.subwords_found)
        self.assertIn("eat", self.app.found_list.get(0, tk.END))
        self.assertEqual(self.app.feedback_label.cget("fg"), ACCENT)

    def test_submit_already_found(self):
        self._guess("eat")
        self._guess("eat")
        self.assertEqual(self.app.subwords_found.count("eat"), 1)
        self.assertEqual(self.app.feedback_label.cget("fg"), FG_WARN)

    def test_submit_uncommon_word(self):
        self._guess("eta")
        self.assertNotIn("eta", self.app.subwords_found)
        self.assertEqual(self.app.feedback_label.cget("fg"), FG_WARN)

    def test_submit_not_a_subword(self):
        self._guess("dog")
        self.assertEqual(self.app.feedback_label.cget("fg"), FG_WRONG)

    def test_finish_won_disables_input(self):
        self.app._finish(won=True)
        self.assertEqual(str(self.app.entry.cget("state")), "disabled")
        self.assertEqual(str(self.app.give_up_btn.cget("state")), "disabled")

    def test_finish_lost_disables_input(self):
        self.app._finish(won=False)
        self.assertEqual(str(self.app.entry.cget("state")), "disabled")
        self.assertEqual(str(self.app.give_up_btn.cget("state")), "disabled")

    def test_finish_lost_shows_missed_words(self):
        self.app.subwords_found = ["eat"]
        self.app._finish(won=False)
        missed = self.app.found_list.get(0, tk.END)
        self.assertIn("ate", missed)
        self.assertIn("tea", missed)
        self.assertNotIn("eat", missed)

    def test_all_subwords_found_triggers_finish(self):
        self._guess("ate")
        self._guess("eat")
        self._guess("tea")
        self.assertEqual(str(self.app.entry.cget("state")), "disabled")


if __name__ == "__main__":
    unittest.main()
