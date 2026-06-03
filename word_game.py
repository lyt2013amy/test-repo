import random


class WordGame:
    MAX_TURNS = 5

    def __init__(self, dictionary: set[str], target: str):
        self.dictionary = {w.lower() for w in dictionary}
        self.target = target.lower()
        self._turns_used = 0
        self._won = False

    def guess(self, word: str) -> str | None:
        """
        Returns hint string if word is valid, None if not in dictionary.
        Hint characters: '1' = correct position, '0' = wrong position, '-' = not in word.
        Invalid guesses do not count toward turn limit.
        """
        word = word.lower()

        if word not in self.dictionary:
            return None

        self._turns_used += 1
        hint = self._compute_hint(word)

        if hint == "1111":
            self._won = True

        return hint

    def _compute_hint(self, word: str) -> str:
        hint = ['-'] * 4
        freq = {}

        # Pass 1: mark exact matches, build freq table from unmatched target letters
        for i in range(4):
            if word[i] == self.target[i]:
                hint[i] = '1'
            else:
                freq[self.target[i]] = freq.get(self.target[i], 0) + 1

        # Pass 2: check misplaced letters using freq table
        for i in range(4):
            if hint[i] == '1':
                continue
            c = word[i]
            if freq.get(c, 0) > 0:
                hint[i] = '0'
                freq[c] -= 1

        return ''.join(hint)

    @property
    def is_won(self) -> bool:
        return self._won

    @property
    def is_over(self) -> bool:
        return self._won or self._turns_used >= self.MAX_TURNS

    @property
    def turns_used(self) -> int:
        return self._turns_used


def main():
    dictionary = {"able", "bell", "boss", "cast", "cash", "knot", "note", "salt"}
    target = random.choice(list(dictionary))
    game = WordGame(dictionary, target)

    print("=== Word Guessing Game ===")
    print("Guess the 4-letter word. You have 5 tries.")
    print("Hint: 1=correct position, 0=wrong position, -=not in word")
    print()

    while not game.is_over:
        word = input(f"Guess ({game.turns_used}/5): ").strip()
        hint = game.guess(word)

        if hint is None:
            print(f"  '{word}' is not a valid word. Try again (turn not used).")
        else:
            print(f"  Hint: {hint}")

    if game.is_won:
        print(f"\nYou won in {game.turns_used} turns!")
    else:
        print(f"\nGame over! The word was: {target}")


if __name__ == "__main__":
    main()
