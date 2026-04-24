from itertools import permutations
from random import randint

def get_word_list():
    word_list = []
    wordfile = open("google-10000-english-no-swears.txt", "r")
    for line in wordfile:
        word = line.rstrip()
        word_list.append(word)
    wordfile.close()
    
    return word_list

def random_two_words(word_list):
    word_index_1 = randint(0, len(word_list) - 1)
    word_index_2 = randint(0, len(word_list) - 1)
    word_1 = word_list[word_index_1]
    word_2 = word_list[word_index_2]
    random_words = [word_1, word_2]
    return random_words

'''Given a list of 0 or more words, find all the subwords of length 3 or more'''
def find_subwords(words):
    all_perms = []
    subwords = []
    word_list = get_word_list()
    word_string = ""
    for word in words:
        word_string = word_string + word
    for i in range(3, len(word_string) + 1):
        perms = permutations(word_string, i)
        for perm in perms:
            perm = list(perm)
            perm = "".join(perm)
            all_perms.append(perm)
    # If the permutation is a word, add it to the subwords list.
    for p in all_perms:
        if p in word_list:
            subwords.append(p)
    subwords.sort()
    return subwords


'''Check whether the user's guess is a subword'''
def check_user_guess(word, subwords):
    is_a_subword = word in subwords
    return is_a_subword




def main():
    print("Hello from wordgame!")


if __name__ == "__main__":
    main()
