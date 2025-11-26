from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
import binascii

# DES initial permutation table
IP_TABLE = [
    58, 50, 42, 34, 26, 18, 10, 2,
    60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6,
    64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17, 9, 1,
    59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5,
    63, 55, 47, 39, 31, 23, 15, 7
]

# DES final permutation table (inverse of IP)
FP_TABLE = [
    40, 8, 48, 16, 56, 24, 64, 32,
    39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30,
    37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28,
    35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26,
    33, 1, 41, 9, 49, 17, 57, 25
]

def permute(bits, table):
    """Permute bits according to table"""
    result = []
    for pos in table:
        result.append(bits[pos - 1])
    return result

def bits_to_hex(bits):
    """Convert bit list to hex string"""
    hex_str = ""
    for i in range(0, len(bits), 4):
        nibble = bits[i:i+4]
        if len(nibble) == 4:
            value = sum(bit * (2 ** (3 - j)) for j, bit in enumerate(nibble))
            hex_str += format(value, 'x')
    return hex_str

def hex_to_bits(hex_str):
    """Convert hex string to bit list"""
    bits = []
    for char in hex_str:
        value = int(char, 16)
        bits.extend([(value >> (3 - i)) & 1 for i in range(4)])
    return bits

def show_permutation_example(plaintext_hex, key_hex):
    """Show initial permutation example"""
    try:
        # Convert to bits
        bits = hex_to_bits(plaintext_hex)
        if len(bits) != 64:
            raise ValueError("Plaintext must be 64 bits (16 hex chars)")
        
        # Apply initial permutation
        permuted = permute(bits, IP_TABLE)
        
        return {
            'original_bits': ''.join(map(str, bits)),
            'permuted_bits': ''.join(map(str, permuted)),
            'original_hex': plaintext_hex,
            'permuted_hex': bits_to_hex(permuted),
            'explanation': "Initial Permutation (IP) rearranges the 64 input bits"
        }
    except Exception as e:
        return {'error': str(e)}

def des_encrypt(plaintext, key_hex=None):
    """
    DES encryption with proper block handling for longer text
    Returns hex-encoded ciphertext and key
    """
    try:
        # Generate random 64-bit key if not provided
        if key_hex:
            key = binascii.unhexlify(key_hex)
            if len(key) != 8:
                raise ValueError("Key must be 16 hex characters (64 bits)")
        else:
            key = binascii.unhexlify('133457799BBCDFF1')[:8]  # Default key
        
        # Convert plaintext to bytes
        plaintext_bytes = plaintext.encode('utf-8')
        
        # Handle longer text with ECB mode (multiple blocks)
        if len(plaintext_bytes) > 8:
            # Pad to multiple of 8 bytes
            plaintext_bytes = pad(plaintext_bytes, DES.block_size)
        else:
            # Pad single block
            plaintext_bytes = pad(plaintext_bytes, DES.block_size)
        
        # Create cipher and encrypt
        cipher = DES.new(key, DES.MODE_ECB)
        ct_bytes = cipher.encrypt(plaintext_bytes)
        
        return {
            'key': binascii.hexlify(key).decode('utf-8'),
            'ciphertext': binascii.hexlify(ct_bytes).decode('utf-8'),
            'plaintext': plaintext,
            'plaintext_hex': binascii.hexlify(pad(plaintext.encode('utf-8'), DES.block_size)).decode('utf-8')
        }
    except Exception as e:
        return {'error': str(e)}

def des_decrypt(ciphertext_hex, key_hex):
    """
    DES decryption
    Returns decrypted plaintext
    """
    try:
        # Convert hex to bytes
        key = binascii.unhexlify(key_hex)
        ciphertext = binascii.unhexlify(ciphertext_hex)
        
        if len(key) != 8:
            raise ValueError("Key must be 16 hex characters (64 bits)")
        
        # Create cipher and decrypt
        cipher = DES.new(key, DES.MODE_ECB)
        pt_bytes = unpad(cipher.decrypt(ciphertext), DES.block_size)
        
        return {
            'plaintext': pt_bytes.decode('utf-8'),
            'key': key_hex,
            'ciphertext': ciphertext_hex
        }
    except Exception as e:
        return {'error': str(e)}

def show_des_rounds_info():
    """Show information about DES rounds"""
    return {
        'total_rounds': 16,
        'algorithm': 'Feistel Network',
        'key_schedule': '16 subkeys generated from 64-bit key',
        'block_size': '64 bits',
        'key_size': '64 bits (56 effective, 8 parity)',
        'explanation': 'DES uses 16 rounds of Feistel encryption with subkey mixing'
    }

# Interactive usage
if __name__ == "__main__":
    print("=== DES Encryption/Decryption ===")
    
    # Encryption
    plaintext = input("Enter plaintext (max 8 chars): ")
    key_input = input("Enter 64-bit key in hex (16 chars, or press Enter for default): ").strip()
    
    if not key_input:
        encrypt_result = des_encrypt(plaintext)
    else:
        encrypt_result = des_encrypt(plaintext, key_input)
    
    if 'error' in encrypt_result:
        print(f"Error: {encrypt_result['error']}")
    else:
        print(f"\nEncryption Results:")
        print(f"Key (hex): {encrypt_result['key']}")
        print(f"Plaintext (hex): {encrypt_result['plaintext_hex']}")
        print(f"Ciphertext (hex): {encrypt_result['ciphertext']}")
        
        # Show permutation example
        perm_example = show_permutation_example(encrypt_result['plaintext_hex'], encrypt_result['key'])
        if 'error' not in perm_example:
            print(f"\nInitial Permutation Example:")
            print(f"Original (hex): {perm_example['original_hex']}")
            print(f"After IP (hex): {perm_example['permuted_hex']}")
            print(f"Explanation: {perm_example['explanation']}")
        
        # Show rounds info
        rounds_info = show_des_rounds_info()
        print(f"\nDES Structure:")
        for key, value in rounds_info.items():
            print(f"{key.replace('_', ' ').title()}: {value}")
        
        # Decryption
        decrypt_result = des_decrypt(encrypt_result['ciphertext'], encrypt_result['key'])
        if 'error' in decrypt_result:
            print(f"\nDecryption Error: {decrypt_result['error']}")
        else:
            print(f"\nDecryption Results:")
            print(f"Decrypted Plaintext: {decrypt_result['plaintext']}")
