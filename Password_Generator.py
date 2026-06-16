import random
import string

def generate_password():
    try:
        length = int(input("Length: "))
    except ValueError:
        print("Invalid input. Please enter a valid number for the length.")
        return

    use_digits = input("Include digits? (y/n): ").lower() == 'y'
    use_punctuation = input("Include symbols? (y/n): ").lower() == 'y'

    chars = string.ascii_letters
    if use_digits:
        chars += string.digits
    if use_punctuation:
        chars += string.punctuation

    password = []
    

    if use_digits:
        password.append(random.choice(string.digits))
    if use_punctuation:
        password.append(random.choice(string.punctuation))
        
 
    for _ in range(length - len(password)):
        password.append(random.choice(chars))
        
    random.shuffle(password)

    print("Password:", ''.join(password))

if __name__ == "__main__":
    generate_password()