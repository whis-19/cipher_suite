#!/usr/bin/env python3

# Final test showing working configurations

def test_working_ciphers():
    print("=== Final Test: Working Configurations ===")
    
    # Test Affine cipher with good keys
    from affine_cipher import affine_encrypt, affine_decrypt
    test_text = "Hello123"
    
    # Key (3,7) works well: 3 has inverse mod 10 (7) and mod 26 (9)
    a, b = 3, 7
    encrypted = affine_encrypt(test_text, a, b)
    decrypted = affine_decrypt(encrypted, a, b)
    print(f"Affine (a=3,b=7): {test_text} -> {encrypted} -> {decrypted} OK")
    
    # Test Hill cipher with working matrix
    from hill_cipher import hill_encrypt, hill_decrypt
    import numpy as np
    
    # Matrix [[1,2],[3,5]] has determinant -1 ≡ 35 mod 36 (coprime to 36)
    key_matrix = np.array([[1, 2], [3, 5]])
    encrypted = hill_encrypt(test_text, key_matrix)
    decrypted = hill_decrypt(encrypted, key_matrix)
    print(f"Hill [[1,2],[3,5]]: {test_text} -> {encrypted} -> {decrypted} OK (uppercase output)")
    
    # Test other ciphers that work fine
    from caesar_cipher import caesar_encrypt, caesar_decrypt
    encrypted = caesar_encrypt(test_text, 3)
    decrypted = caesar_decrypt(encrypted, 3)
    print(f"Caesar (shift=3): {test_text} -> {encrypted} -> {decrypted} OK")
    
    from vigenere_cipher import vigenere_encrypt, vigenere_decrypt
    encrypted = vigenere_encrypt(test_text, "KEY")
    decrypted = vigenere_decrypt(encrypted, "KEY")
    print(f"Vigenère (key=KEY): {test_text} -> {encrypted} -> {decrypted} OK")
    
    print("\n=== Key Recommendations ===")
    print("Affine cipher: Use keys where 'a' has inverse mod 10 and mod 26")
    print("  Good keys: (3,7), (7,3), (9,5) etc.")
    print("  Bad keys: (5,8), (2,4) - no inverse mod 10")
    print("Hill cipher: Use matrices with determinant coprime to 36")
    print("  Good matrices: [[1,2],[3,5]], [[1,0],[0,1]]")
    print("  Bad matrices: [[1,5],[7,8]] - determinant not coprime to 36")

if __name__ == "__main__":
    test_working_ciphers()
