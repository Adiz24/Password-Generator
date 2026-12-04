
import random
import string


# Password Generator
def generate_password(length, characters):

    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password


# Password Strength Checker
def check_strength(password):

    score = 0

    if any(c.islower() for c in password):
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c in string.punctuation for c in password):
        score += 1

    if len(password) >= 12:
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 3:
        return "Medium"
    else:
        return "Strong"


# Password History
history = []


# Main Program
while True:

    print("\n================================")
    print("       PASSWORD GENERATOR")
    print("================================")

    print("1. Generate Password")
    print("2. View Password History")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        try:

            length = int(input("\nEnter password length (4-128): "))

            if length < 4 or length > 128:
                print("Invalid length! Choose between 4 and 128.")
                continue

            characters = ""

            print("\nSelect character types:")

            upper = input("Include Uppercase? (y/n): ").lower()
            lower = input("Include Lowercase? (y/n): ").lower()
            digits = input("Include Numbers? (y/n): ").lower()
            symbols = input("Include Symbols? (y/n): ").lower()

            if upper == "y":
                characters += string.ascii_uppercase

            if lower == "y":
                characters += string.ascii_lowercase

            if digits == "y":
                characters += string.digits

            if symbols == "y":
                characters += string.punctuation

            if not characters:
                print("\nPlease select at least one character type.")
                continue

            count = int(input("\nHow many passwords to generate? "))

            if count < 1 or count > 20:
                print("Choose between 1 and 20 passwords.")
                continue

            print("\n======= GENERATED PASSWORDS =======")

            for i in range(count):

                password = generate_password(length, characters)

                history.append(password)

                strength = check_strength(password)

                print(f"\nPassword {i + 1}: {password}")
                print(f"Strength: {strength}")

            print("\n===================================")

        except ValueError:

            print("\nInvalid input! Please enter a valid number.")

    elif choice == "2":

        print("\n======= PASSWORD HISTORY =======")

        if len(history) == 0:
            print("No passwords generated yet.")

        else:
            for i, password in enumerate(history, start=1):
                print(f"{i}. {password}")

    elif choice == "3":

        print("\nThank you for using Password Generator!")
        break

    else:

        print("\nInvalid choice! Please select 1, 2 or 3.")
