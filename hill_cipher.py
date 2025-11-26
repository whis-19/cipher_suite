import numpy as np

def mod_inverse_matrix(matrix, modulus):
    det = int(np.round(np.linalg.det(matrix)))
    try:
        det_inv = pow(det % modulus, -1, modulus)
        matrix_mod_inv = (det_inv * np.round(det * np.linalg.inv(matrix)).astype(int)) % modulus
        return matrix_mod_inv
    except ValueError:
        # Matrix is not invertible for this modulus
        return None

def text_to_numbers(text):
    numbers = []
    for char in text:
        if char.isalpha():
            numbers.append(ord(char.upper()) - ord('A'))  # A=0, B=1, ..., Z=25
        elif char.isdigit():
            numbers.append(26 + int(char))  # 0=26, 1=27, ..., 9=35
    return numbers

def numbers_to_text(numbers):
    text = ""
    for num in numbers:
        if 0 <= num <= 25:
            text += chr(num + ord('A'))  # Letters (always uppercase for simplicity)
        elif 26 <= num <= 35:
            text += str(num - 26)  # Numbers 0-9
    return text

def pad_text(text, size):
    # Filter to alphanumeric characters and convert to uppercase
    filtered_text = ""
    for char in text:
        if char.isalpha() or char.isdigit():
            filtered_text += char.upper() if char.isalpha() else char
    text = filtered_text
    
    # Pad with 'X' to make length divisible by size
    while len(text) % size != 0:
        text += 'X'
    return text

def hill_encrypt(plaintext, key_matrix):
    n = key_matrix.shape[0]
    plaintext = pad_text(plaintext, n)
    numbers = text_to_numbers(plaintext)
    result = ''
    for i in range(0, len(numbers), n):
        block = np.array(numbers[i:i+n])
        cipher_block = np.dot(key_matrix, block) % 36  # Use modulus 36 for letters+digits
        result += numbers_to_text(cipher_block)
    return result

def hill_decrypt(ciphertext, key_matrix):
    n = key_matrix.shape[0]
    # Convert ciphertext to uppercase for processing
    ciphertext = ciphertext.upper()
    numbers = text_to_numbers(ciphertext)
    inv_key = mod_inverse_matrix(key_matrix, 36)  # Use modulus 36 for letters+digits
    
    if inv_key is None:
        return "Matrix is not invertible for modulus 36. Cannot decrypt."
    
    result = ''
    for i in range(0, len(numbers), n):
        block = np.array(numbers[i:i+n])
        plain_block = np.dot(inv_key, block) % 36
        result += numbers_to_text(plain_block)
    return result

# Example usage
if __name__ == "__main__":
    # Matrix that is invertible mod 36 (determinant = 1, which is coprime to 36)
    key_matrix = np.array([[1, 0], [0, 1]])  # Identity matrix - always invertible
    # Alternative: [[1, 2], [3, 5]] has det = -1 ≡ 35 mod 36, which is coprime to 36
    # key_matrix = np.array([[1, 2], [3, 5]])
    plaintext = input("Enter plaintext for Hill Cipher: ")
    encrypted = hill_encrypt(plaintext, key_matrix)
    decrypted = hill_decrypt(encrypted, key_matrix)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)
