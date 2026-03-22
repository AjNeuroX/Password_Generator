import random
import string
def generator_password(length, use_numbers, use_symbols):
    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation

    characters = letters

    if use_numbers:
        characters += numbers
    if use_symbols:
        characters += symbols

    password = ""
    for i in range(length):
        password += random.choice(characters)
        
    return password


while True:
    print("\n===== PASSWORD GENERATOR =====")
    try:
        length = int(input("Enter the password length: "))
        if length <= 0:
            print("Enter a positive ineteger")
            continue
    except ValueError:
        print("Enter a valid number")
        continue
    num_choice = input("Include numbers (yes/no): ").lower() == "yes"
    sym_choice = input("Include symbols? (yes/no): ").lower() == "yes"
    password = generator_password(length, num_choice, sym_choice)
    print("Generated Password: ", password)
    again = input("Generate another? (yes/no): ").lower()
    if again != "yes":
        print("Goodbye ")
        break

