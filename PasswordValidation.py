import re
print("A Simple Password Validation Program")

print("Instructions: Please enter a password that meets the following criteria:")
print("- At least 8 characters long")
print("- Contains at least one uppercase letter")
print("- Contains at least one lowercase letter")
print("- Contains at least one digit")

password = input("Enter your password: ")

pattern_length = r'.{8,}'
pattern_uppercase = r'[A-Z]'
pattern_lowercase = r'[a-z]'
pattern_digit = r'\d'

password_valid = True

re.match(pattern_length, password) or (print("Error: Password must be at least 8 characters long.") and (password_valid := False))
re.search(pattern_uppercase, password) or (print("Error: Password must contain at least one uppercase letter.") and (password_valid := False))
re.search(pattern_lowercase, password) or (print("Error: Password must contain at least one lowercase letter.") and (password_valid := False))
re.search(pattern_digit, password) or (print("Error: Password must contain at least one digit.") and (password_valid := False))
if password_valid:
    print("Password is valid.")
