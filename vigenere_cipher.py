def generate_vigenere_key(text, keyword):
    keyword = list(keyword)
    if len(text) == len(keyword):
        return keyword
    else:
        for i in range(len(text) - len(keyword)):
            keyword.append(keyword[i % len(keyword)])
    return "".join(keyword)

def vigenere_encrypt(text, keyword):
    key = generate_vigenere_key(text, keyword)
    cipher = ""
    for i in range(len(text)):
        if text[i].isalpha():
            offset = 65 if text[i].isupper() else 97
            cipher += chr((ord(text[i]) + ord(key[i]) - 2 * offset) % 26 + offset)
        elif text[i].isdigit():
            # For digits, convert key character to numeric value
            key_val = ord(key[i].upper()) - ord('A') if key[i].isalpha() else int(key[i]) % 10
            cipher += str((int(text[i]) + key_val) % 10)
        else:
            cipher += text[i]
    return cipher

def vigenere_decrypt(cipher, keyword):
    key = generate_vigenere_key(cipher, keyword)
    orig = ""
    for i in range(len(cipher)):
        if cipher[i].isalpha():
            offset = 65 if cipher[i].isupper() else 97
            orig += chr((ord(cipher[i]) - ord(key[i]) + 26) % 26 + offset)
        elif cipher[i].isdigit():
            # For digits, convert key character to numeric value
            key_val = ord(key[i].upper()) - ord('A') if key[i].isalpha() else int(key[i]) % 10
            orig += str((int(cipher[i]) - key_val + 10) % 10)
        else:
            orig += cipher[i]
    return orig

# Example usage:
if __name__ == "__main__":
    message = input("Enter plaintext for Vigenère Cipher: ")
    key = input("Enter keyword: ")
    encrypted = vigenere_encrypt(message, key)
    decrypted = vigenere_decrypt(encrypted, key)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)
