import unittest

from wordgame import get_word_list

class TestWordgame(unittest.TestCase):
    def test_wordlist_not_empty(self):
        word_list = get_word_list()
        try:
            word = word_list[0]
        except IndexError:
            assert False, "Word list is empty"
        
        # self.assertEqual(word, "a")

