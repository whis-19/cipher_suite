def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

def is_valid_key(a, modulus):
    """Check if 'a' has a modular inverse for the given modulus"""
    return mod_inverse(a, modulus) is not None

def affine_encrypt(text, a, b):
    # Check if key is valid for both letters (mod 26) and digits (mod 10)
    if not is_valid_key(a, 26) or not is_valid_key(a, 10):
        raise ValueError(f"Key 'a'={a} is not valid. For full alphanumeric support, 'a' must have modular inverses for both mod 26 and mod 10.")
    
    result = ""
    for char in text:
        if char.isalpha():
            offset = 65 if char.isupper() else 97
            result += chr(((a * (ord(char) - offset) + b) % 26) + offset)
        elif char.isdigit():
            # Apply affine transformation to digits (0-9 cycle)
            result += str(((a * int(char) + b) % 10))
        else:
            result += char
    return result

def affine_decrypt(cipher, a, b):
    # Check if key is valid for both letters (mod 26) and digits (mod 10)
    if not is_valid_key(a, 26) or not is_valid_key(a, 10):
        raise ValueError(f"Key 'a'={a} is not valid. For full alphanumeric support, 'a' must have modular inverses for both mod 26 and mod 10.")
    
    result = ""
    a_inv = mod_inverse(a, 26)
    a_inv_10 = mod_inverse(a, 10)
    
    for char in cipher:
        if char.isalpha():
            offset = 65 if char.isupper() else 97
            result += chr((a_inv * ((ord(char) - offset - b)) % 26) + offset)
        elif char.isdigit():
            # Apply inverse affine transformation to digits
            result += str((a_inv_10 * ((int(char) - b) % 10)) % 10)
        else:
            result += char
    return result

# Example usage:
if __name__ == "__main__":
    message = input("Enter plaintext for Affine Cipher: ")
    a = int(input("Enter key 'a': "))
    b = int(input("Enter key 'b': "))
    encrypted = affine_encrypt(message, a, b)
    decrypted = affine_decrypt(encrypted, a, b)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)
