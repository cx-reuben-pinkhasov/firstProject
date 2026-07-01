import re


def is_valid_email(email):
    pattern = r'^[a-zA-Z0-9._]+@[a-zA-Z0-9]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


print(is_valid_email("user@example.com"))       # True
print(is_valid_email("invalid-email@.com"))      # False
print(is_valid_email("john.doe_1@gmail.com"))    # True
print(is_valid_email("@missing.com"))            # False
print(is_valid_email("no_at_sign.com"))          # False
