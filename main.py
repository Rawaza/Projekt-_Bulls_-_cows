# main.py — Bulls & Cows (console)
# Single-file solution with small focused functions (PEP8, type hints).

import random

LENGTH = 4
SEPARATOR = "-" * 47


def generate_secret(length: int = LENGTH) -> str:
    """Generate a unique-digit number (no leading zero)."""
    first = random.choice("123456789")
    pool = [d for d in "0123456789" if d != first]
    rest = random.sample(pool, length - 1)
    return first + "".join(rest)


def is_valid_guess(guess: str, length: int = LENGTH) -> tuple[bool, list[str]]:
    """Validate user's guess; return (ok, list_of_errors)."""
    errors: list[str] = []

    if len(guess) != length:
        errors.append(f"Your guess must have exactly {length} digits.")
    if not guess.isdigit():
        errors.append("Only digits are allowed.")
    else:
        if guess[0] == "0":
            errors.append("The number must not start with zero.")
        if len(set(guess)) != len(guess):
            errors.append("All digits must be unique.")

    return (len(errors) == 0, errors)


def evaluate_guess(secret: str, guess: str) -> tuple[int, int]:
    """Return (bulls, cows) for given secret and guess."""
    bulls = sum(s == g for s, g in zip(secret, guess))
    cows = sum(ch in secret for ch in guess) - bulls
    return bulls, cows


def plural(n: int, singular: str, plural_form: str | None = None) -> str:
    """Return singular/plural word for n (e.g., 1 bull vs 2 bulls)."""
    return singular if n == 1 else (plural_form or singular + "s")


def print_intro(length: int = LENGTH) -> None:
    """Print the game intro exactly as required."""
    print("Hi there!")
    print(SEPARATOR)
    print(f"I've generated a random {length} digit number for you.")
    print("Let's play a bulls and cows game.")
    print(SEPARATOR)
    print("Enter a number:")
    print(SEPARATOR)


def main() -> None:
    secret = generate_secret(LENGTH)
    attempts = 0

    print_intro(LENGTH)

    while True:
        guess = input(">>> ").strip()
        ok, errors = is_valid_guess(guess, LENGTH)

        if not ok:
            # Print all reasons clearly and ask again
            print(" ".join(errors))
            print(SEPARATOR)
            continue

        attempts += 1
        bulls, cows = evaluate_guess(secret, guess)

        if bulls == LENGTH:
            print("Correct, you've guessed the right number")
            print(f"in {attempts} {plural(attempts, 'guess', 'guesses')}!")
            print(SEPARATOR)
            print("That's amazing!")
            break

        print(f"{bulls} {plural(bulls, 'bull', 'bulls')}, "
              f"{cows} {plural(cows, 'cow', 'cows')}")
        print(SEPARATOR)


if __name__ == "__main__":
    main()
