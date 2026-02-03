class GuessGame:
    def __init__(self, country_names):
        self.country_names = set(country_names)
        self.guessed = set()

    def check_guess(self, guess: str) -> bool:
        guess = guess.strip().lower()

        if guess in self.country_names and guess not in self.guessed:
            self.guessed.add(guess)
            return True

        return False
