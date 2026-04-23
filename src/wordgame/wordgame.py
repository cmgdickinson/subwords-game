from random import randint

def get_word_list():
    word_list = []
    wordfile = open("words_alpha.txt", "r")
    for line in wordfile:
        word = line.rstrip()
        word_list.append(word)
    
    return word_list

def random_two_words(word_list):
    word_index_1 = randint(0, len(word_list) - 1)
    word_index_2 = randint(0, len(word_list) - 1)
    word_1 = word_list[word_index_1]
    word_2 = word_list[word_index_2]
    random_words = [word_1, word_2]
    return random_words









def main():
    print("Hello from wordgame!")


if __name__ == "__main__":
    main()
