def generate_playfair_matrix(keyword):
    keyword = ''.join(dict.fromkeys(keyword.upper().replace('J', 'I')))
    matrix = []
    for c in keyword:
        if c not in matrix and c.isalpha():
            matrix.append(c)
    # Add remaining letters, then numbers 0-9 to fill 5x5 matrix
    remaining_chars = "ABCDEFGHIKLMNOPQRSTUVWXYZ0123456789"
    for c in remaining_chars:
        if len(matrix) < 25 and c not in matrix:
            matrix.append(c)
    return [matrix[i:i+5] for i in range(0, 25, 5)]

def find_position(matrix, char):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == char:
                return i, j
    return None, None  # Return None if character not found

def playfair_process(text):
    text = text.upper().replace("J", "I")
    # Filter to only alphanumeric characters
    filtered_text = ""
    for char in text:
        if char.isalpha() or char.isdigit():
            filtered_text += char
    text = filtered_text
    
    i = 0
    processed = ""
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else 'X'
        if a == b:
            processed += a + 'X'
            i += 1
        else:
            processed += a + b
            i += 2
    if len(processed) % 2 != 0:
        processed += 'X'
    return processed

def playfair_encrypt(text, matrix):
    text = playfair_process(text)
    result = ""
    for i in range(0, len(text), 2):
        a, b = text[i], text[i+1]
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)
        
        # Skip if characters not found in matrix
        if r1 is None or r2 is None:
            result += a + b
            continue
            
        if r1 == r2:
            result += matrix[r1][(c1+1)%5] + matrix[r2][(c2+1)%5]
        elif c1 == c2:
            result += matrix[(r1+1)%5][c1] + matrix[(r2+1)%5][c2]
        else:
            result += matrix[r1][c2] + matrix[r2][c1]
    return result

def playfair_decrypt(cipher, matrix):
    result = ""
    for i in range(0, len(cipher), 2):
        a, b = cipher[i], cipher[i+1]
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)
        
        # Skip if characters not found in matrix
        if r1 is None or r2 is None:
            result += a + b
            continue
            
        if r1 == r2:
            result += matrix[r1][(c1-1)%5] + matrix[r2][(c2-1)%5]
        elif c1 == c2:
            result += matrix[(r1-1)%5][c1] + matrix[(r2-1)%5][c2]
        else:
            result += matrix[r1][c2] + matrix[r2][c1]
    return result

# Example usage:
if __name__ == "__main__":
    message = input("Enter plaintext for Playfair Cipher: ")
    keyword = input("Enter keyword: ")
    matrix = generate_playfair_matrix(keyword)
    encrypted = playfair_encrypt(message, matrix)
    decrypted = playfair_decrypt(encrypted, matrix)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)
