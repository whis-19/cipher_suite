def row_trans_encrypt(text, key):
    key_order = sorted([(char, i) for i, char in enumerate(key)])
    num_cols = len(key)
    num_rows = -(-len(text) // num_cols)  # Ceiling division
    padded_text = text.ljust(num_rows * num_cols, 'X')

    matrix = [list(padded_text[i:i+num_cols]) for i in range(0, len(padded_text), num_cols)]
    result = ''
    for _, index in key_order:
        for row in matrix:
            result += row[index]
    return result

def row_trans_decrypt(cipher, key):
    key_order = sorted([(char, i) for i, char in enumerate(key)])
    num_cols = len(key)
    num_rows = -(-len(cipher) // num_cols)
    matrix = [['' for _ in range(num_cols)] for _ in range(num_rows)]

    k = 0
    for _, index in key_order:
        for row in range(num_rows):
            if k < len(cipher):
                matrix[row][index] = cipher[k]
                k += 1

    return ''.join(''.join(row) for row in matrix).rstrip('X')

# Example usage
if __name__ == "__main__":
    text = input("Enter plaintext for Row Transposition Cipher: ")
    key = input("Enter numerical key (e.g. '3142'): ")
    encrypted = row_trans_encrypt(text, key)
    decrypted = row_trans_decrypt(encrypted, key)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)
