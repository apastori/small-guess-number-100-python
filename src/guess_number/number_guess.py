"""Number guessing game logic: 0-100, optional attempt limit, higher/lower hints."""

import random


def play(max_attempts: int | None = None) -> None:
    """Run a terminal number guessing game (0-100 inclusive).

    Args:
        max_attempts: Optional limit on guesses. If None, attempts are unlimited.

    """
    secret: int = random.randint(0, 100)
    attempts: int = 0

    if max_attempts is not None:
        print(f'Guess the number (0-100). You have {max_attempts} attempt(s).')
    else:
        print('Guess the number (0-100). Unlimited attempts.')

    while True:
        raw_input: str = input('Your guess: ').strip()
        try:
            guess: int = int(raw_input)
        except ValueError:
            print('Invalid input: please enter an integer.')
            continue
        if guess < 0 or guess > 100:
            print('Please enter a number between 0 and 100 (inclusive).')
            continue

        attempts += 1

        if guess == secret:
            print(
                f'Correct! The number was {secret}. You guessed it in {attempts} attempt(s).'
            )
            return
        if guess < secret:
            hint = f'The number is higher than {guess}.'
        else:
            hint = f'The number is lower than {guess}.'
        if max_attempts is not None:
            remaining = max_attempts - attempts
            print(f'{hint} ({remaining} attempt(s) remaining)')
        else:
            print(f'{hint} (attempt {attempts})')
        print()

        if max_attempts is not None and attempts >= max_attempts:
            print(f'No attempts left, game is lost. The number was {secret}.')
            return
