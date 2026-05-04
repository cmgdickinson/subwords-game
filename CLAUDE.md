# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

Tests must be run from `src/wordgame/` because the word list files are loaded via relative paths:

```bash
# Run all tests
cd src/wordgame && python3 -m unittest test_wordgame

# Run a single test class
cd src/wordgame && python3 -m unittest test_wordgame.TestEfficientFindSubwords

# Run a single test
cd src/wordgame && python3 -m unittest test_wordgame.TestEfficientFindSubwords.test_subwords_are_sensible

# Play the game
cd src/wordgame && python3 wordgame.py
```

## Architecture

All logic lives in `src/wordgame/wordgame.py`. There is no build step.

The game picks two random words from a common word list, then challenges the player to find all "subwords" — words of length 3–5 that can be spelled using only the letters (respecting counts) from those two words.

Two word lists are used:
- `google-10000-english-no-swears.txt` — common words, used for scoring
- `words_alpha.txt` — larger dictionary, used only to recognise valid-but-uncommon guesses without counting them toward the score

There are two subword-finding implementations. `find_subwords` uses permutations (slow, kept as reference). `efficient_find_subwords` uses letter-count comparison and is what `main()` actually calls.

**Known issue:** all file paths are relative, so the game and tests only work when run from `src/wordgame/`.
