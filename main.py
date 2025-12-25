# main.py
import os
import time
import sys
from cryptography.fernet import Fernet

# -----------------------------
# File & Key Paths
# -----------------------------
FILE_PATH = r"files/test.txt"
KEY_PATH = r"keys/secret.key"

# -----------------------------
# Generate and save a secret key
# -----------------------------
def generate_key():
    key = Fernet.generate_key()
    os.makedirs("keys", exist_ok=True)
    with open(KEY_PATH, "wb") as key_file:
        key_file.write(key)
    return key

# -----------------------------
# Load existing key
# -----------------------------
def load_key():
    return open(KEY_PATH, "rb").read()

# -----------------------------
# Encrypt file
# -----------------------------
def encrypt_file():
    if not os.path.exists(KEY_PATH):
        key = generate_key()
    else:
        key = load_key()

    fernet = Fernet(key)

    with open(FILE_PATH, "rb") as file:
        data = file.read()

    encrypted_data = fernet.encrypt(data)

    with open(FILE_PATH, "wb") as file:
        file.write(encrypted_data)

    print("✅ File successfully encrypted!")
    sys.stdout.flush()

# -----------------------------
# Decrypt file (disk + terminal)
# -----------------------------
def decrypt_file():
    key = load_key()
    fernet = Fernet(key)

    with open(FILE_PATH, "rb") as file:
        encrypted_data = file.read()

    decrypted_data = fernet.decrypt(encrypted_data)

    # Write decrypted data back to file
    with open(FILE_PATH, "wb") as file:
        file.write(decrypted_data)

    print("\n=== FILE CONTENT START ===\n")
    print(decrypted_data.decode())
    print("\n=== FILE CONTENT END ===\n")
    sys.stdout.flush()

    expiry_timer(decrypted_data)

# -----------------------------
# Expiry Timer + Auto Re-Encrypt
# -----------------------------
def expiry_timer(original_data, seconds=20):
    print(f"\n⏳ File accessible for {seconds} seconds...")
    sys.stdout.flush()

    time.sleep(seconds)

    # Clear terminal
    os.system("cls" if os.name == "nt" else "clear")

    print("⛔ Time expired!")
    print("🔒 Re-encrypting file...")
    sys.stdout.flush()

    key = load_key()
    fernet = Fernet(key)
    encrypted_data = fernet.encrypt(original_data)

    with open(FILE_PATH, "wb") as file:
        file.write(encrypted_data)

    print("✅ File successfully re-encrypted!")
    sys.stdout.flush()

# -----------------------------
# Main Menu
# -----------------------------
def main():
    print("=== Secure CLI File Viewer ===")
    print("1. Encrypt File")
    print("2. Decrypt File (20 seconds view)")

    choice = input("Enter your choice: ")

    if choice == "1":
        encrypt_file()
    elif choice == "2":
        decrypt_file()
    else:
        print("❌ Invalid choice")

# -----------------------------
# Run Program
# -----------------------------
if __name__ == "__main__":
    main()
