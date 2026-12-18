
def caesar_cipher(text, shift):
    result = ""

    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)

        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)

        else:
            result += char

    return result


# Input message and key
message = input("Enter the message: ")
shift = int(input("Enter the shift key: "))

# Encryption
encrypted = caesar_cipher(message, shift)
print("Encrypted message:", encrypted)

# Decryption
decrypted = caesar_cipher(encrypted, -shift)
print("Decrypted message:", decrypted)
