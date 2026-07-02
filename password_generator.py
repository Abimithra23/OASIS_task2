"""
Password Generator - CLI Tool
Generates strong, random passwords based on user-defined criteria.
"""

import random
import string


def get_character_pool(use_upper, use_lower, use_digits, use_symbols):
    """Build the character pool based on selected types."""
    pool = ""
    if use_upper:
        pool += string.ascii_uppercase
    if use_lower:
        pool += string.ascii_lowercase
    if use_digits:
        pool += string.digits
    if use_symbols:
        pool += string.punctuation
    return pool


def ensure_criteria(use_upper, use_lower, use_digits, use_symbols):
    """Return a list of one guaranteed character per selected type."""
    guaranteed = []
    if use_upper:
        guaranteed.append(random.choice(string.ascii_uppercase))
    if use_lower:
        guaranteed.append(random.choice(string.ascii_lowercase))
    if use_digits:
        guaranteed.append(random.choice(string.digits))
    if use_symbols:
        guaranteed.append(random.choice(string.punctuation))
    return guaranteed


def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    """Generate a random password matching all specified criteria."""
    pool = get_character_pool(use_upper, use_lower, use_digits, use_symbols)

    # Guarantee at least one character from each selected type
    guaranteed = ensure_criteria(use_upper, use_lower, use_digits, use_symbols)

    # Fill the rest of the password from the full pool
    remaining = [random.choice(pool) for _ in range(length - len(guaranteed))]

    # Shuffle so guaranteed characters aren't always at the start
    password_chars = guaranteed + remaining
    random.shuffle(password_chars)

    return "".join(password_chars)


def prompt_yes_no(prompt):
    """Prompt for a yes/no answer, return True for yes."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Please enter 'y' or 'n'.")


def get_length():
    """Prompt user for a valid password length (minimum 8)."""
    while True:
        raw = input("Password length (minimum 8): ").strip()
        if not raw.isdigit():
            print("  Invalid input. Please enter a whole number.")
            continue
        length = int(raw)
        if length < 8:
            print("  Length must be at least 8 characters.")
            continue
        return length


def get_character_types():
    """Prompt user to choose character types; at least 2 must be selected."""
    print("\nSelect character types to include (at least 2 required):")
    while True:
        use_upper   = prompt_yes_no("  Uppercase letters (A-Z)? [y/n]: ")
        use_lower   = prompt_yes_no("  Lowercase letters (a-z)? [y/n]: ")
        use_digits  = prompt_yes_no("  Numbers (0-9)?            [y/n]: ")
        use_symbols = prompt_yes_no("  Symbols (!@#$...)?        [y/n]: ")

        selected = sum([use_upper, use_lower, use_digits, use_symbols])
        if selected < 2:
            print("\n  You must select at least 2 character types. Try again.\n")
        else:
            return use_upper, use_lower, use_digits, use_symbols


def main():
    print("=" * 40)
    print("       Password Generator")
    print("=" * 40)

    while True:
        length = get_length()
        use_upper, use_lower, use_digits, use_symbols = get_character_types()

        password = generate_password(length, use_upper, use_lower, use_digits, use_symbols)

        print(f"\nGenerated password: {password}\n")

        if not prompt_yes_no("Generate another password? [y/n]: "):
            print("Goodbye!")
            break
        print()


if __name__ == "__main__":
    main()
