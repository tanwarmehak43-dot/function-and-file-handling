import random
import string

def generate_password():
    length = int(input("Enter password length: "))
    chars = string.ascii_letters + string.digits
    password = "".join(random.choice(chars) for i in range(length))
    print("Generated Password:", password)

def validate_password():
    password = input("Enter password: ")

    if len(password) >= 8:
        print("Strong password")
    else:
        print("Weak password")

while True:
    print("\n1.Generate Password 2.Validate Password 3.Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        generate_password()
    elif choice == "2":
        validate_password()
    elif choice == "3":
        break