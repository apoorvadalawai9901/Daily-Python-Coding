import re

print("===== Email Validator =====")

email = input("Enter your email address: ")

pattern = r'^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$'

if re.match(pattern, email):
    print("Valid email address!")
else:
    print("Invalid email address!")