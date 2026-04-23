import unittest

from wordgame import get_word_list, random_two_words

class TestGetWordList(unittest.TestCase):
    
    def test_wordlist_not_empty(self):
        word_list = get_word_list()
        try:
            word = word_list[0]
        except IndexError:
            assert False, "Word list is empty"


class TestRandomTwoWords(unittest.TestCase):

    def test_two_words_generated(self):
        generated_words = random_two_words(["hello, I, am, a, test"])
        self.assertEqual(len(generated_words), 2)


    def test_words_are_in_list(self):
        word_list = ["hello, I, am, a, test"]
        generated_words = random_two_words(word_list)
        assert(generated_words[0], generated_words[1] in word_list)
