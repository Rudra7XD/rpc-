

import random
import string

def generate_password(length=12, use_special=True):
    """Generate a random password."""
    chars = string.ascii_letters + string.digits
    if use_special:
        chars += string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))


passwords = [generate_password(length=random.randint(8, 16)) for _ in range(5)]
print("Random Passwords:")
for pwd in passwords:
    print(pwd)



def is_strong(password):
    return (
        len(password) >= 8 and
        any(c.islower() for c in password) and
        any(c.isupper() for c in password) and
        any(c.isdigit() for c in password) and
        any(c in string.punctuation for c in password)
    )

print("\nPassword Strength Check:")
for pwd in passwords:
    print(f"{pwd}: {'Strong' if is_strong(pwd) else 'Weak'}")


strong_passwords = [pwd for pwd in passwords if is_strong(pwd)]
print("\nStrong Passwords:", strong_passwords)

if __name__ == "__main__":
    while True:
        user_pwd = input("\nEnter a strong password: ")
        if is_strong(user_pwd):
            print("Great! Your password is strong.")
            break
        else:
            print("Password is weak. Try again with at least 8 characters, including upper, lower, digit, and special.")
