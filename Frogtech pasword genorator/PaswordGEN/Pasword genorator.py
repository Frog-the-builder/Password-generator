import random
import time

uppercase = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
lowercase = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
numbers = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "1", "2", "3", "4", "5", "6", "7", "8", "9", "1", "2", "3", "4", "5", "6", "7", "8"]
specials = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "+", "[", "]", "{", "}", "|", ";", ":", "'", ",", ".", "<", ">", "/", "?"]


all_sets = [uppercase, lowercase, lowercase, numbers, specials]

def generate_password(length=12):
    password = ""
    for _ in range(length):
        char_set = random.choice(all_sets)
        password += random.choice(char_set)
    return password


def save_password(password, filename="passwords.txt"):
    with open(filename, "a") as file:
        file.write(password + "\n")



print(generate_password())

time.sleep(999)
