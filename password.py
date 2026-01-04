def check_password(password):
    score = 0
    has_upper = False
    has_lower = False
    has_digit = False

    if len(password) >= 8:
        score += 1

    for ch in password:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True

    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_digit:
        score += 1

    return score


def login():
    saved_username = "admin"
    saved_password = "Password123"

    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == saved_username and password == saved_password:
        print("Login Successful ")
    else:
        print("Invalid Username or Password ")


while True:
    print("\n------ MENU ------")
    print("1. Check Password Strength")
    print("2. Login System")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        pwd = input("Enter password: ")
        result = check_password(pwd)

        if result == 4:
            print(f"Password Strength: STRONG ({result}/4)")
        elif result == 3:
            print(f"Password Strength: MEDIUM ({result}/4)")
        else:
            print(f"Password Strength: WEAK ({result}/4)")

    elif choice == "2":
        login()

    elif choice == "3":
        print("Exiting program....")
        break

    else:
        print("Invalid choice! Please try again.")
