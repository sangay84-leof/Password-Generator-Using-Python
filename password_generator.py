"""
password_generator.py

Description:
This Python script generates a random, secure password for the user. 
The user can specify the desired length of the password.
The password includes a mix of uppercase letters, lowercase letters, digits, and special characters.

Usage:
1. Run the script in a Python environment.
2. Enter the desired password length when prompted.
3. The script will generate and display a random password.

Example:
$ python password_generator.py
Enter desired password length: 12
Generated password: G8@vB2q!rTz#
"""

import random
import string

def generate_password(length):
    if length < 4:
        print("Password length should be at least 4 characters.")
        return None

    # Ensure at least one character from each category
    characters = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]

    if length > 4:
        characters += random.choices(
            string.ascii_letters + string.digits + string.punctuation,
            k=length-4
        )

    random.shuffle(characters)
    return ''.join(characters)

if __name__ == "__main__":
    try:
        length = int(input("Enter desired password length: "))
        password = generate_password(length)
        if password:
            print(f"Generated password: {password}")
    except ValueError:
        print("Invalid input! Please enter a number.")
