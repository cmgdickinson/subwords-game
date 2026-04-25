import unittest

from wordgame import get_word_list, random_two_words, find_subwords
from wordgame import check_user_guess, efficient_find_subwords, subwords_remaining

class TestWordList(unittest.TestCase):
    
    def test_wordlist_not_empty(self):
        word_list = get_word_list()
        try:
            word = word_list[0]
        except IndexError:
            assert False, "Word list is empty"


    def test_no_short_words(self):
        word_list = get_word_list()
        self.assertTrue("a" not in word_list)


    def test_includes_length_3_words(self):
        word_list = get_word_list()
        self.assertTrue("the" in word_list)


class TestRandomTwoWords(unittest.TestCase):

    def test_two_words_generated(self):
        generated_words = random_two_words(["hello", "I", "am", "a", "test"])
        self.assertEqual(len(generated_words), 2)


    def test_words_are_in_list(self):
        word_list = ["hello", "I", "am", "a", "test"]
        generated_words = random_two_words(word_list)
        assert(generated_words[0] in word_list) 
        assert(generated_words[1] in word_list)


class TestFindSubwords(unittest.TestCase):

    def test_subwords_list_not_empty(self):
        word_list = get_word_list()
        subwords = find_subwords(["i", "am"], word_list)
        try:
            word = subwords[0]
        except IndexError:
            assert False, "Word list is empty"


    def test_all_subwords_are_in_word_list(self):
        word_list = get_word_list()
        subwords = find_subwords(["test", "am"], word_list)
        for word in subwords:
            assert word in word_list


    def test_subwords_are_sensible(self):
        word_list = get_word_list()
        subwords = find_subwords(["at", "e"], word_list)
        self.assertEqual(subwords, ["ate", "eat", "tea"])


class TestEfficientFindSubwords(unittest.TestCase):

    def test_subwords_list_not_empty(self):
        word_list = get_word_list()
        subwords = efficient_find_subwords(["i", "am"], word_list)
        try:
            word = subwords[0]
        except IndexError:
            assert False, "Word list is empty"


    def test_all_subwords_are_in_word_list(self):
        word_list = get_word_list()
        subwords = efficient_find_subwords(["test", "am"], word_list)
        word_list = get_word_list()
        for word in subwords:
            assert word in word_list


    def test_subwords_are_sensible(self):
        word_list = get_word_list()
        subwords = efficient_find_subwords(["at", "e"], word_list)
        subwords.sort()
        self.assertEqual(subwords, ["ate", "eat", "tea"])


class TestUserWord(unittest.TestCase):

    def test_subword_returns_true(self):
        subwords = ["ate", "eat", "tea"]
        self.assertTrue(check_user_guess("eat", subwords))

    
    def test_not_subword_returns_false(self):
        subwords = ["ate", "eat", "tea"]
        self.assertFalse(check_user_guess("hello", subwords))


class TestRemainingSubwords(unittest.TestCase):

    def test_no_subwords_found(self):
        subwords = ["ate", "eat", "tea"]
        subwords_found = []
        self.assertEqual(subwords, subwords_remaining(subwords, subwords_found))

    
    def test_some_subwords_found(self):
        subwords = ["ate", "eat", "tea"]
        subwords_found = ["ate", "tea"]
        self.assertEqual(["eat"], subwords_remaining(subwords, subwords_found))