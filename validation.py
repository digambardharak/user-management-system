import re


def validate_username(username):
    if len(username) < 5:
        return False, "Username must be at least 5 characters long."

    return True, "Username is valid."


# Temporary testing code
'''
print(validate_username("abc"))
print(validate_username("digambar"))
'''


def validate_password(password):
    if len(password) < 8:
        return False, "Password must be at least 8 characters long."

    if not re.search(r"[A-Z]", password):
        return False, "Password must contain an uppercase letter."

    if not re.search(r"[a-z]", password):
        return False, "Password must contain a lowercase letter."

    if not re.search(r"\d", password):
        return False, "Password must contain a digit."

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False, "Password must contain a special character."

    return True, "Password is strong."


def passwords_match(password, retyped_password):
    if password != retyped_password:
        return False, "Passwords do not match."

    return True, "Passwords match."