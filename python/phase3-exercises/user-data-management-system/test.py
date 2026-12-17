import re

def is_valid_format(email):
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.fullmatch(pattern, email))

print(is_valid_format("user@example.com"))  # True
print(is_valid_format("user@.com"))         
print(is_valid_format(""))