username = input("Enter username: ")
email = input("Enter email: ")
password = input("Enter password: ")
valid = True
if username == "" or len(username) < 5:
    print("Username must be at least 5 characters")
    valid = False
if "@" not in email or "." not in email:
    print("Email must contain '@' and '.'")
    valid = False
number_found = False
for i in password:
    if i.isdigit():
        number_found = True
        break
if len(password) < 8:
    print("Password must be at least 8 characters")
    valid = False
if number_found == False:
    print("Password must contain at least one number")
    valid = False
if valid == True:
    print("Registration successful")
