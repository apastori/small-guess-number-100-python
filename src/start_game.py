"""Entry point to run the number guessing game. Use: python -m src.start_game [attempts]."""

import argparse

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Guess the number (0-100).')
    parser.add_argument(
        'attempts',
        nargs='?',
        type=int,
        default=None,
        help='Optional limit on number of guesses (default: unlimited)',
    )
    args = parser.parse_args()
    if args.attempts is not None and args.attempts < 1:
        parser.error('attempts must be at least 1')
    from src.guess_number import play

    play(max_attempts=args.attempts)
