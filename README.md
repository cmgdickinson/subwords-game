# WordGame

A word puzzle game. Two random words are chosen, and your challenge is to find all the words of length 3 or more that can be spelled using only the letters from those two words.

There are two ways to play: a command-line version and a graphical (Tkinter) version. All commands below run from the repository root.

## How to play

Command-line version:

```
python3 src/wordgame/wordgame.py
```

You'll be shown two starting words, then prompted to type your guesses one at a time. Type `q` to quit early — if you do, the words you missed will be revealed.

Graphical version:

```
python3 src/wordgame/wordgame_gui.py
```

A window opens showing the two words and a count of how many remain. Type a word and press Enter; correct words are added to the list. Press **Give Up** to reveal the words you missed.

**Rules:**
- Guesses must be 3 or more letters long
- You can only use letters that appear in the two starting words (repeated letters count)
- Uncommon words are recognised but don't count toward your score

## Running the tests

```
python3 -m unittest discover -s src/wordgame -p "test_*.py"
```

## Requirements

Python 3.12+, no external dependencies. The graphical version also needs Tkinter (included with most Python installations) and a display.

## License

The source code in this repository is released under the MIT License — see [LICENSE](LICENSE).

## Data sources and licenses

This project bundles two third-party word lists, which are **not** covered by the MIT License above. They retain their original terms:

- **`google-10000-english-no-swears.txt`** — a list of the ~10,000 most common English words, from [first20hours/google-10000-english](https://github.com/first20hours/google-10000-english), derived from the Google Trillion Word Corpus via Peter Norvig's compilation. Per that project's license, use is permitted for **educational and personal/research purposes** under a combination of the Linguistic Data Consortium (LDC) license on the underlying corpus, Norvig's MIT license for his contributions, and US fair-use doctrine. It is not offered under a blanket redistribution/commercial license.
- **`words_alpha.txt`** — a large alphabetic-only English dictionary from [dwyl/english-words](https://github.com/dwyl/english-words), released under the [Unlicense](https://unlicense.org/) (public domain dedication).

If you reuse this project, please retain this attribution. Note that the Google-derived list's terms limit it to educational/personal/research use; for unrestricted or commercial distribution, substitute a word-frequency list under a permissive license (e.g. MIT or CC0).
