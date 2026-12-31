password = input("Enter a test password: ")

has_number = any(char.isdigit() for char in password)
has_capital = any(char.isupper() for char in password)
has_symbol = any(not char.isalnum() for char in password)

print("Has number:", has_number)
print("Has capital letter:", has_capital)
print("Has symbol:", has_symbol)

if len(password) >= 8 and has_number and has_capital and has_symbol:
    print("Result: STRONG password")
else:
    print("Result: WEAK password")
