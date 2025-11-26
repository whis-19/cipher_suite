def rail_fence_encrypt(text, depth):
    rail = ['' for _ in range(depth)]
    dir_down = False
    row = 0

    for char in text:
        rail[row] += char
        if row == 0 or row == depth - 1:
            dir_down = not dir_down
        row += 1 if dir_down else -1

    return ''.join(rail)

def rail_fence_decrypt(cipher, depth):
    rail = [['\n' for _ in range(len(cipher))] for _ in range(depth)]
    dir_down = None
    row, col = 0, 0

    # Mark positions with '*'
    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        elif row == depth - 1:
            dir_down = False
        rail[row][col] = '*'
        col += 1
        row += 1 if dir_down else -1

    # Fill the rail with cipher text
    index = 0
    for i in range(depth):
        for j in range(len(cipher)):
            if rail[i][j] == '*' and index < len(cipher):
                rail[i][j] = cipher[index]
                index += 1

    # Read the message in zigzag
    result = ''
    row, col = 0, 0
    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        elif row == depth - 1:
            dir_down = False
        result += rail[row][col]
        col += 1
        row += 1 if dir_down else -1

    return result

# Example usage
if __name__ == "__main__":
    text = input("Enter plaintext for Rail Fence Cipher: ")
    depth = int(input("Enter rail depth: "))
    encrypted = rail_fence_encrypt(text, depth)
    decrypted = rail_fence_decrypt(encrypted, depth)
    print("Encrypted:", encrypted)
    print("Decrypted:", decrypted)
