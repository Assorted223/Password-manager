from cryptography.fernet import Fernet
import json
import os

KEY_FILE = "secret.key"
DATA_FILE = "passwords.json"


# Generate key first time
def generate_key():
    key = Fernet.generate_key()
    with open(KEY_FILE, "wb") as file:
        file.write(key)


def load_key():
    return open(KEY_FILE, "rb").read()


if not os.path.exists(KEY_FILE):
    generate_key()

key = load_key()
fernet = Fernet(key)


# Load saved passwords
def load_data():
    if not os.path.exists(DATA_FILE):
        return {}

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


def add_password():
    website = input("Website: ")
    username = input("Username: ")
    password = input("Password: ")

    encrypted_password = fernet.encrypt(password.encode()).decode()

    data = load_data()
    data[website] = {
        "username": username,
        "password": encrypted_password
    }

    save_data(data)
    print("✅ Password Saved Securely")


def view_password():
    website = input("Enter website: ")

    data = load_data()

    if website in data:
        encrypted_password = data[website]["password"]
        decrypted = fernet.decrypt(
            encrypted_password.encode()).decode()

        print("Username:", data[website]["username"])
        print("Password:", decrypted)
    else:
        print("No entry found")


while True:
    print("\n1. Add Password")
    print("2. View Password")
    print("3. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_password()

    elif choice == "2":
        view_password()

    elif choice == "3":
        break