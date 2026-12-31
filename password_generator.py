import secrets
import string

characters = string.ascii_letters + string.digits + "!@#$%^&*"

password = ""
for i in range(16):
    password = password + secrets.choice(characters)

print("Generated password:", password)
