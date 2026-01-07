def brute_force():
    print("Brute forcer module loaded")  # DEBUG LINE

    username = input("Enter username: ")
    password_file = input("Enter password file path: ")

    try:
        with open(password_file, "r") as file:
            for password in file:
                password = password.strip()
                print(f"Trying password: {password}")

                # DEMO success condition
                if password == "admin123":
                    print(f"\n[SUCCESS] Password found: {password}")
                    return

        print("\n[FAILED] Password not found")

    except FileNotFoundError:
        print("Password file not found!")
