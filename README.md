# WordGame

A command-line word puzzle game. Two random words are chosen, and your challenge is to find all the words of length 3 or more that can be spelled using only the letters from those two words.

## How to play

```
cd src/wordgame
python3 wordgame.py
```

You'll be shown two starting words, then prompted to type your guesses one at a time. Type `q` to quit early — if you do, the words you missed will be revealed.

**Rules:**
- Guesses must be 3 or more letters long
- You can only use letters that appear in the two starting words (repeated letters count)
- Uncommon words are recognised but don't count toward your score

## Running the tests

```
cd src/wordgame
python3 -m unittest test_wordgame
```

## Requirements

Python 3.12+, no external dependencies.
