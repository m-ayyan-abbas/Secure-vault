
print("================================")
print("       SECURE VAULT")
print("================================")

print("Welcome to SecureVault!")
print("Your personal password manager.")


print("================================")
print("         SECURE VAULT       ")




import hashlib
import secrets
import json
import os
import string
import base64
from cryptography.fernet import Fernet

print("===== SECURE VAULT =====")

config_file = "vault_config.json"
vault_file = "vault_data.enc"

# MASTER PASSWORD

if not os.path.exists(config_file):
    print("\nCreate Master Password")
    master = input("New Password: ")

    salt = secrets.token_bytes(16)

    key = hashlib.pbkdf2_hmac(
        "sha256", master.encode(), salt, 200000
    )

    data = {
        "salt": salt.hex(),
        "password_hash": key.hex()
    }

    with open(config_file, "w") as file:
        json.dump(data, file)

    print("Master Password Created!")

else:
    with open(config_file, "r") as file:
        data = json.load(file)

    master = input("\nEnter Master Password: ")
   
    print("Entered length:", len(master))

    salt = bytes.fromhex(data["salt"])

    key = hashlib.pbkdf2_hmac(
        "sha256", master.encode(), salt, 200000
    )

    if not secrets.compare_digest(
        key.hex(), data["password_hash"]
    ):
        print("Access Denied!")
        exit()

    print("Access Granted!")

# ENCRYPTION KEY

fernet_key = base64.urlsafe_b64encode(key)
cipher = Fernet(fernet_key)

def load_vault():
    if os.path.exists(vault_file):
        with open(vault_file, "rb") as file:
            encrypted_data = file.read()

        decrypted_data = cipher.decrypt(encrypted_data)
        return json.loads(decrypted_data)

    return []

def save_vault(entries):
    data = json.dumps(entries).encode()
    encrypted_data = cipher.encrypt(data)

    with open(vault_file, "wb") as file:
        file.write(encrypted_data)

# MAIN MENU

while True:
    print("\n===== MAIN MENU =====")
    print("1. Add Password")
    print("2. View Passwords")
    print("3. Delete Password")
    print("4. Generate Password")
    print("5. Exit")

    choice = input("\nChoose Option: ")

    if choice == "1":
        website = input("Website Name: ")
        username = input("Username: ")
        password = input("Password: ")

        entries = load_vault()

        entries.append({
            "website": website,
            "username": username,
            "password": password
        })

        save_vault(entries)
        print("Password Saved Securely!")

    elif choice == "2":
        entries = load_vault()

        if not entries:
            print("Vault is Empty!")

        for i, entry in enumerate(entries, 1):
            print("\nEntry:", i)
            print("Website:", entry["website"])
            print("Username:", entry["username"])
            print("Password:", entry["password"])

    elif choice == "3":
        entries = load_vault()

        for i, entry in enumerate(entries, 1):
            print(i, entry["website"])

        number = int(input("Enter Entry Number to Delete: "))

        if 1 <= number <= len(entries):
            entries.pop(number - 1)
            save_vault(entries)
            print("Entry Deleted!")
        else:
            print("Invalid Entry Number!")

    elif choice == "4":
        characters = (
            string.ascii_letters
            + string.digits
            + string.punctuation
        )

        generated = "".join(
            secrets.choice(characters) for i in range(16)
        )

        print("Generated Password:", generated)

    elif choice == "5":
        print("SecureVault Closed!")
        break

    else:
        print("Invalid Option!")


