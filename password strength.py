import math
import re

# Common weak passwords (dictionary leak simulation)
COMMON_PASSWORDS = {
    "password", "123456", "123456789", "qwerty", "abc123",
    "password123", "admin", "welcome", "letmein", "iloveyou"
}

def calculate_entropy(password):
    charset = 0

    if re.search(r"[a-z]", password):
        charset += 26
    if re.search(r"[A-Z]", password):
        charset += 26
    if re.search(r"[0-9]", password):
        charset += 10
    if re.search(r"[^a-zA-Z0-9]", password):
        charset += 32

    if charset == 0:
        return 0

    entropy = len(password) * math.log2(charset)
    return round(entropy, 2)


def check_policy(password):
    feedback = []

    length = len(password) >= 8
    uppercase = bool(re.search(r"[A-Z]", password))
    lowercase = bool(re.search(r"[a-z]", password))
    digit = bool(re.search(r"[0-9]", password))
    special = bool(re.search(r"[^a-zA-Z0-9]", password))

    if not length:
        feedback.append("Use at least 8 characters.")
    if not uppercase:
        feedback.append("Add at least one uppercase letter.")
    if not lowercase:
        feedback.append("Add at least one lowercase letter.")
    if not digit:
        feedback.append("Include at least one digit.")
    if not special:
        feedback.append("Include at least one special character.")

    return length, uppercase, lowercase, digit, special, feedback


def classify_strength(entropy, is_common):
    if is_common:
        return "Weak"

    if entropy < 40:
        return "Weak"
    elif entropy < 60:
        return "Moderate"
    elif entropy < 80:
        return "Strong"
    else:
        return "Exceptional"


def main():
    print("====== Password Strength Evaluator ======")

    password = input("Enter your password: ")

    entropy = calculate_entropy(password)

    length, upper, lower, digit, special, feedback = check_policy(password)

    common = password.lower() in COMMON_PASSWORDS

    strength = classify_strength(entropy, common)

    print("\n--------- RESULT ---------")
    print("Password Entropy:", entropy, "bits")
    print("Strength:", strength)

    if common:
        print("Warning: This password appears in a common password list.")

    print("\nPolicy Check")
    print("Length (8+):", "Pass" if length else "Fail")
    print("Uppercase:", "Pass" if upper else "Fail")
    print("Lowercase:", "Pass" if lower else "Fail")
    print("Digit:", "Pass" if digit else "Fail")
    print("Special Character:", "Pass" if special else "Fail")

    if feedback:
        print("\nSuggestions:")
        for item in feedback:
            print("-", item)
    else:
        print("\nExcellent! Your password satisfies all policy requirements.")

if __name__ == "__main__":
    main()