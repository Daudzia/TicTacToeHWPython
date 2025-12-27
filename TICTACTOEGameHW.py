import random
import string
length = int(input("Enter password length (minimum 4): "))
if length < 4:
    print("Password length must be at least 4.")
else:
    lower = random.choice(string.ascii_lowercase)
    upper = random.choice(string.ascii_uppercase)
    number = random.choice(string.digits)
    special = random.choice("!@#$%")
    password_list = [lower, upper, number, special]
    all_chars = string.ascii_letters + string.digits + "!@#$%"
    for i in range(length - 4):
        password_list.append(random.choice(all_chars))
    random.shuffle(password_list)
    password = ""
    for char in password_list:
        password += char
    print("Your random password is:", password)
