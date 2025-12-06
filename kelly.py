# -----------------------------
# MODULE: caesar_cipher.py
# -----------------------------

def encrypt(message, key):
    result = ""
    for char in message:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base + key) % 26 + base
            result += chr(shifted)
        else:
            result += char
    return result


def decrypt(message, key):
    result = ""
    for char in message:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base - key) % 26 + base
            result += chr(shifted)
        else:
            result += char
    return result


def get_user_choice():
    print("=== Caesar Cipher Program ===")
    choice = input("Do you want to Encrypt or Decrypt? (E/D): ").lower()
    return choice


def get_user_inputs():
    message = input("Enter your message: ")
    key = int(input("Enter key (1–25): "))
    return message, key


def main():
    choice = get_user_choice()
    message, key = get_user_inputs()

    if choice == "e":
        print("\nEncrypted message:", encrypt(message, key))
    elif choice == "d":
        print("\nDecrypted message:", decrypt(message, key))
    else:
        print("\nInvalid choice!")


# Run only if executed directly
if __name__ == "__main__":
    main()
