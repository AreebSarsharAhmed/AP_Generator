import random
import string

def yes_no(prompt: str) -> bool:
    while True:
        ans = input(prompt).strip().lower()
        if ans in ("y", "yes"):
            return True
        if ans in ("n", "no"):
            return False
        print("Please type y/n.")

def get_int(prompt: str, min_val: int = 1, max_val: int = 10_000) -> int:
    while True:
        try:
            val = int(input(prompt))
            if min_val <= val <= max_val:
                return val
            print(f"Enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("Enter a valid number.")

def generate_password(length: int, use_upper: bool, use_digits: bool, use_special: bool) -> str:
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    special = "!@#$%^&*()-_=+[]{};:,.?/"

    pool = lower
    must_have = [random.choice(lower)]  # ensure at least 1 lowercase

    if use_upper:
        pool += upper
        must_have.append(random.choice(upper))

    if use_digits:
        pool += digits
        must_have.append(random.choice(digits))

    if use_special:
        pool += special
        must_have.append(random.choice(special))

    if length < len(must_have):
        raise ValueError(
            f"Length must be at least {len(must_have)} for the options you selected."
        )

    remaining = length - len(must_have)
    password_chars = must_have + [random.choice(pool) for _ in range(remaining)]
    random.shuffle(password_chars)
    return "".join(password_chars)

def main():
    print("=== Password Generator ===")
    length = get_int("How many total characters? (min 4): ", min_val=4, max_val=256)

    use_special = yes_no("Include special characters? (y/n): ")
    use_digits = yes_no("Include numbers? (y/n): ")
    use_upper = yes_no("Include uppercase letters? (y/n): ")

    try:
        pwd = generate_password(length, use_upper, use_digits, use_special)
        print("\nGenerated Password:\n", pwd)
    except ValueError as e:
        print("\nError:", e)

if __name__ == "__main__":
    main()
