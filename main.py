import string
import random

lowercase_alphabet = string.ascii_lowercase
uppercase_alphabet = string.ascii_uppercase
special_chars_list = ['!', '#', '$', '%', '&', '(', ')', '*', '+', ',', '-', '/', ':', ';', '<', '=', '>', '?', '@',
                      '[', ']', '^', '_', '{', '|', '}', '~']

main_option = int(input(
    "Choose an option:\n1 - Create your own password\n"
    "2 - Generate a strong password automatically\nWhich do you pick: "))


def analyze_strength(password):
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in special_chars_list for c in password)
    length = len(password)

    score = sum([has_upper, has_lower, has_digit, has_special])

    if length >= 12 and score == 4:
        return "Very Strong "
    elif length >= 8 and score >= 3:
        return "Strong "
    elif length >= 6 and score >= 2:
        return "Moderate ️"
    else:
        return "Weak  — consider adding more variety"


def print_analysis(password):
    num_uppercase = sum(1 for c in password if c.isupper())
    num_lowercase = sum(1 for c in password if c.islower())
    num_digits = sum(1 for c in password if c.isdigit())
    num_symbols = sum(1 for c in password if c in special_chars_list)
    strength = analyze_strength(password)

    print(f"\nPassword Analysis:\n"
          f"  Length:               {len(password)}\n"
          f"  Uppercase Letters:    {num_uppercase}\n"
          f"  Lowercase Letters:    {num_lowercase}\n"
          f"  Numbers:              {num_digits}\n"
          f"  Special Characters:   {num_symbols}\n"
          f"  Password Strength:    {strength}")


def options():
    if main_option == 2:
        # Generates random counts for each type
        num_lower = random.randint(4, 6)
        num_upper = random.randint(1, 3)
        num_numbers = random.randint(1, 3)
        num_special = random.randint(1, 3)

        # Generates random characters
        chosen_letters = [random.choice(lowercase_alphabet) for _ in range(num_lower)]
        chosen_letters_up = [random.choice(uppercase_alphabet) for _ in range(num_upper)]
        chosen_numbers = [str(random.randint(0, 9)) for _ in range(num_numbers)]
        chosen_char = [random.choice(special_chars_list) for _ in range(num_special)]

        # Combines all into one password list and shuffles
        password_list = chosen_letters + chosen_letters_up + chosen_numbers + chosen_char
        random.shuffle(password_list)
        password = "".join(password_list)

        print(f"Your generated password is: {password}")
        print_analysis(password)

    elif main_option == 1:
        print("Let's build your password step by step — just answer a few quick questions.")

        # Lowercase Letters
        use_lower = input("Do you want lowercase letters in your password? (yes/no): ").strip().lower()
        lower_part = ""
        if use_lower == "yes":
            while True:
                try:
                    count = int(input("  How many lowercase letters would you like? "))
                    if count < 0:
                        print("  Let's keep it positive — enter a number of 0 or more.")
                    else:
                        break
                except ValueError:
                    print("  Hmm, that doesn't look like a number. Try again.")
            lower_part = "".join(random.choice(lowercase_alphabet) for _ in range(count))

        # Uppercase Letters
        use_upper = input("How about uppercase letters? (yes/no): ").strip().lower()
        upper_part = ""
        if use_upper == "yes":
            while True:
                try:
                    count = int(input("  How many uppercase letters? "))
                    if count < 0:
                        print("  Enter a number of 0 or more.")
                    else:
                        break
                except ValueError:
                    print("  That doesn't look like a number. Try again.")
            upper_part = "".join(random.choice(uppercase_alphabet) for _ in range(count))

        # Numbers
        use_numbers = input("Would you like to throw in some numbers? (yes/no): ").strip().lower()
        number_part = ""
        if use_numbers == "yes":
            while True:
                try:
                    count = int(input("  How many numbers? "))
                    if count < 0:
                        print("  Enter a number of 0 or more.")
                    else:
                        break
                except ValueError:
                    print("  That doesn't look like a number. Try again.")
            number_part = "".join(str(random.randint(0, 9)) for _ in range(count))

        # Special Characters
        use_special = input("Any special characters ( @, #, $)? (yes/no): ").strip().lower()
        special_part = ""
        if use_special == "yes":
            while True:
                try:
                    count = int(input("  How many special characters? "))
                    if count < 0:
                        print("  Enter a number of 0 or more.")
                    else:
                        break
                except ValueError:
                    print("  That doesn't look like a number. Try again.")
            special_part = "".join(random.choice(special_chars_list) for _ in range(count))

        # Builds and Shuffles
        password_list = list(lower_part + upper_part + number_part + special_part)

        if not password_list:
            print("Looks like you didn't pick anything — no password to create! Try running the program again.")
            return

        random.shuffle(password_list)
        password = "".join(password_list)

        print(f"Here's your custom password: {password}")
        print_analysis(password)


options()