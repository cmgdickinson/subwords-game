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

'''Given a list of 0 or more words, find all the subwords of length 3 to 5'''
def find_subwords(words):
    all_perms = []
    subwords = []
    word_list = get_word_list()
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


'''Check whether the user's guess is a subword'''
def check_user_guess(word, subwords):
    is_a_subword = word in subwords
    return is_a_subword


'''Update the list of subwords the user has found.'''
def subword_found(subword, subwords_found):
    if subword not in subwords_found:
        print("That is a subword!")
        subwords_found.append(subword)
    else:
        print("You've found this subword already.")
    
    return(subwords_found)



def main():
    word_list = get_word_list()
    start_words = random_two_words(word_list)
    print("Find all the subwords of " + start_words[0] + " " + start_words[1])
    subwords_found = []
    subwords = find_subwords(start_words)
    while True:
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
            subwords_found = subword_found(guess, subwords_found)
        else:
            print("That is not a subword. Try again.")

if __name__ == "__main__":
    main()
