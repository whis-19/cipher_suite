def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            offset = 65 if char.isupper() else 97
            result += chr((ord(char) - offset + shift) % 26 + offset)
        elif char.isdigit():
            # Apply shift to digits (0-9 cycle)
            result += str((int(char) + shift) % 10)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

# Example usage:
if __name__ == "__main__":
    message = input("Enter plaintext for Caesar Cipher: ")
    shift = int(input("Enter shift value: "))
    encrypted = caesar_encrypt(message, shift)
    decrypted = caesar_decrypt(encrypted, shift)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)
