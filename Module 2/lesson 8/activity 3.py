while True:
    password = input("Create a password: ")
    has_upper = False
    has_digit = False
    for character in password:
        if character.isupper():
            has_upper = True
        elif character.isdigit():
            has_digit = True
    if len(password) < 8:
        print("Passwords must have at least 8 characters")
        continue
    elif not has_upper:
        print("Password must have an uppercase letter")
        continue
    elif not has_digit:
        print("Password must have a number")
        continue
    else:
        print("Password accepted")
        break