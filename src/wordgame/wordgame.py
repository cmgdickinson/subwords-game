from itertools import permutations
from pathlib import Path
from random import randint

_HERE = Path(__file__).parent

def get_word_list(filename = "google-10000-english-no-swears.txt"):
    '''Get a list of English words of length 3 or more'''
    word_list = []
    wordfile = open(_HERE / filename, "r")
    for line in wordfile:
        word = line.rstrip()
        if len(word) >= 3:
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

def find_subwords(words, word_list):
    '''Given a list of 0 or more words, find all the subwords of length 3 to 5'''
    # Brute-force approach: generate every permutation of the input letters at
    # lengths 3–5, then check each against the word list. Kept as a reference
    # implementation; use efficient_find_subwords for gameplay.
    all_perms = []
    subwords = []
    word_string = ""
    for word in words:
        word_string = word_string + word
    for i in range(3, 6):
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


def efficient_find_subwords(words, word_list):
    '''Find subwords of given words by checking each word in the wordlist against given words'''
    subwords = []
    given_word_letters = {}
    word_string = ""
    # Count how many of each letter there are in the given words
    for word in words:
        word_string = word_string + word
    for letter in word_string:
        given_word_letters[letter] = given_word_letters.get(letter, 0) + 1
    # Do the same for each word in the wordlist
    for word in word_list:
        wordlist_letters = {}
        for letter in word:
            wordlist_letters[letter] = wordlist_letters.get(letter, 0) + 1
        # A word is a valid subword if every letter it needs appears in the
        # given words at least as many times. We count matching keys and break
        # early on the first failure; if every key passed, key_count equals
        # the total number of distinct letters in the candidate word.
        key_count = 0
        for key in wordlist_letters:
            if key in given_word_letters:
                if wordlist_letters[key] <= given_word_letters[key]:
                    key_count += 1
                else:
                    break
            else:
                break
        if key_count == len(wordlist_letters):
            subwords.append(word)

    return subwords


def check_user_guess(word, subwords):
    '''Check whether the user's guess is a subword'''
    is_a_subword = word in subwords
    return is_a_subword


def subwords_remaining(subwords, subwords_found):
    remaining = subwords
    for word in subwords_found:
        remaining.remove(word)
    remaining.sort()
    return remaining


def main():
    word_list = get_word_list()
    # A larger dictionary used only to recognise uncommon guesses — valid
    # English words that don't appear in the common list and so don't count
    # toward the player's score.
    long_word_list = get_word_list("words_alpha.txt")
    start_words = random_two_words(word_list)
    print("Find all the subwords of " + start_words[0] + " " + start_words[1])
    subwords_found = []
    subwords = efficient_find_subwords(start_words, word_list)
    extra_subwords = efficient_find_subwords(start_words, long_word_list)
    num_remaining = len(subwords)
    while num_remaining > 0:
        guess = str(input("Type a subword: "))
        if guess == "q":
            break
        elif not guess.isalpha():
            print("Your word must be letters only.")
            continue
        elif len(guess) < 3:
            print("Your guess is too short.")
            continue

        if check_user_guess(guess, subwords):
            if guess not in subwords_found:
                print("That is a subword!")
                subwords_found.append(guess)
                num_remaining -= 1
                print("Number of subwords left to find: ", num_remaining)
            else:
                print("You've found this subword already.")
        else:
            if check_user_guess(guess, extra_subwords):
                print("This is an uncommon word! It won't be counted towards your score.")
            else:
                print("That is not a subword. Try again.")
    # If user quits before finding all subwords, give them the remaining subwords.
    if num_remaining == 0:
        print("You have found all the subwords!")
    else:
        remaining = subwords_remaining(subwords, subwords_found)
        print("These are the subwords you didn't find: ")
        print(remaining)

if __name__ == "__main__":
    main()
