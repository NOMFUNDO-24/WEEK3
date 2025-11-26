


# Define a dictionary to store usernames and passwords
users = {
    "user1": "password1",
    "user2": "password2",
    "admin": "admin123"
}

def register_user():
    username = input("Enter a username: ")
    if username in users:
        print("Username already exists. Please try again.")
        return
    password = input("Enter a password: ")
    users[username] = password
    print("User registered successfully!")

def login_user():
    username = input("Enter your username: ")
    if username not in users:
        print("Username not found. Please register first.")
        return
    password = input("Enter your password: ")
    if password == users[username]:
        print("Login successful!")
    else:
        print("Incorrect password. Please try again.")

def main():
    while True:
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            register_user()
        elif choice == "2":
            login_user()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()









