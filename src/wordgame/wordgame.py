

def get_word_list():
    word_list = []
    wordfile = open("words_alpha.txt", "r")
    for line in wordfile:
        word = line.rstrip()
        word_list.append(word)
    
    return word_list










def main():
    print("Hello from wordgame!")


if __name__ == "__main__":
    main()
