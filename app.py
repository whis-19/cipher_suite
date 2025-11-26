#!/usr/bin/env python3

import streamlit as st
import numpy as np
from Crypto.Cipher import AES, DES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import binascii
import hashlib
import base64

# Import all cipher functions
from caesar_cipher import caesar_encrypt, caesar_decrypt
from affine_cipher import affine_encrypt, affine_decrypt
from vigenere_cipher import vigenere_encrypt, vigenere_decrypt
from playfair_cipher import playfair_encrypt, playfair_decrypt, generate_playfair_matrix
from hill_cipher import hill_encrypt, hill_decrypt
from rail_fence_cipher import rail_fence_encrypt, rail_fence_decrypt
from row_transposition_cipher import row_trans_encrypt, row_trans_decrypt
from aes_cipher import aes_encrypt, aes_decrypt
from des_cipher import des_encrypt, des_decrypt
from diffie_hellman import diffie_hellman_key_exchange

# Page configuration
st.set_page_config(
    page_title="Advanced Cryptography Suite",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .cipher-section {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1rem;
    }
    .success {
        color: #2e8b57;
        font-weight: bold;
    }
    .error {
        color: #dc143c;
        font-weight: bold;
    }
    .warning {
        color: #ff8c00;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Main title
st.markdown('<h1 class="main-header">🔐 Advanced Cryptography Suite</h1>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.selectbox(
    "Choose Algorithm Category",
    ["Classical Ciphers", "Modern Cryptography", "Key Exchange", "About"]
)

if page == "Classical Ciphers":
    st.markdown('<h2>📜 Classical Ciphers (with Number Support)</h2>', unsafe_allow_html=True)
    st.info("✨ All classical ciphers now support both letters AND numbers!")
    
    cipher_type = st.selectbox(
        "Select Classical Cipher",
        ["Caesar Cipher", "Affine Cipher", "Vigenère Cipher", "Playfair Cipher", 
         "Hill Cipher", "Rail Fence Cipher", "Row Transposition Cipher"]
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="cipher-section">', unsafe_allow_html=True)
        st.subheader("🔤 Encryption")
        plaintext = st.text_area("Enter Plaintext (supports letters & numbers):", height=100, 
                                value="Hello123World456")
        
        if cipher_type == "Caesar Cipher":
            shift = st.number_input("Shift Value:", min_value=1, max_value=25, value=3)
            if st.button("🔒 Encrypt Caesar"):
                try:
                    result = caesar_encrypt(plaintext, shift)
                    st.success(f"Encrypted: {result}")
                except Exception as e:
                    st.error(f"Error: {e}")
                    
        elif cipher_type == "Affine Cipher":
            col_a, col_b = st.columns(2)
            with col_a:
                a = st.number_input("Key 'a':", min_value=1, max_value=25, value=3)
            with col_b:
                b = st.number_input("Key 'b':", min_value=0, max_value=25, value=7)
            
            if st.button("🔒 Encrypt Affine"):
                try:
                    result = affine_encrypt(plaintext, a, b)
                    st.success(f"Encrypted: {result}")
                except ValueError as e:
                    st.error(f"Key Error: {e}")
                except Exception as e:
                    st.error(f"Error: {e}")
                    
        elif cipher_type == "Vigenère Cipher":
            key = st.text_input("Keyword:", value="KEY123")
            if st.button("🔒 Encrypt Vigenère"):
                try:
                    result = vigenere_encrypt(plaintext, key)
                    st.success(f"Encrypted: {result}")
                except Exception as e:
                    st.error(f"Error: {e}")
                    
        elif cipher_type == "Playfair Cipher":
            key = st.text_input("Keyword:", value="PLAYFAIR123")
            if st.button("🔒 Encrypt Playfair"):
                try:
                    matrix = generate_playfair_matrix(key)
                    result = playfair_encrypt(plaintext, matrix)
                    st.success(f"Encrypted: {result}")
                except Exception as e:
                    st.error(f"Error: {e}")
                    
        elif cipher_type == "Hill Cipher":
            st.info("Using matrix [[1,2],[3,5]] (invertible mod 36)")
            if st.button("🔒 Encrypt Hill"):
                try:
                    key_matrix = np.array([[1, 2], [3, 5]])
                    result = hill_encrypt(plaintext, key_matrix)
                    st.success(f"Encrypted: {result}")
                except Exception as e:
                    st.error(f"Error: {e}")
                    
        elif cipher_type == "Rail Fence Cipher":
            depth = st.number_input("Rail Depth:", min_value=2, max_value=10, value=3)
            if st.button("🔒 Encrypt Rail Fence"):
                try:
                    result = rail_fence_encrypt(plaintext, depth)
                    st.success(f"Encrypted: {result}")
                except Exception as e:
                    st.error(f"Error: {e}")
                    
        elif cipher_type == "Row Transposition Cipher":
            key = st.text_input("Key (permutation):", value="3142")
            if st.button("🔒 Encrypt Row Transposition"):
                try:
                    result = row_trans_encrypt(plaintext, key)
                    st.success(f"Encrypted: {result}")
                except Exception as e:
                    st.error(f"Error: {e}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="cipher-section">', unsafe_allow_html=True)
        st.subheader("🔓 Decryption")
        ciphertext = st.text_area("Enter Ciphertext:", height=100)
        
        if cipher_type == "Caesar Cipher":
            shift = st.number_input("Shift Value:", min_value=1, max_value=25, value=3, key="decrypt_shift")
            if st.button("🔓 Decrypt Caesar"):
                try:
                    result = caesar_decrypt(ciphertext, shift)
                    st.success(f"Decrypted: {result}")
                except Exception as e:
                    st.error(f"Error: {e}")
                    
        elif cipher_type == "Affine Cipher":
            col_a, col_b = st.columns(2)
            with col_a:
                a = st.number_input("Key 'a':", min_value=1, max_value=25, value=3, key="decrypt_a")
            with col_b:
                b = st.number_input("Key 'b':", min_value=0, max_value=25, value=7, key="decrypt_b")
            
            if st.button("🔓 Decrypt Affine"):
                try:
                    result = affine_decrypt(ciphertext, a, b)
                    st.success(f"Decrypted: {result}")
                except ValueError as e:
                    st.error(f"Key Error: {e}")
                except Exception as e:
                    st.error(f"Error: {e}")
                    
        elif cipher_type == "Vigenère Cipher":
            key = st.text_input("Keyword:", value="KEY123", key="decrypt_key")
            if st.button("🔓 Decrypt Vigenère"):
                try:
                    result = vigenere_decrypt(ciphertext, key)
                    st.success(f"Decrypted: {result}")
                except Exception as e:
                    st.error(f"Error: {e}")
                    
        elif cipher_type == "Playfair Cipher":
            key = st.text_input("Keyword:", value="PLAYFAIR123", key="playfair_key")
            if st.button("🔓 Decrypt Playfair"):
                try:
                    matrix = generate_playfair_matrix(key)
                    result = playfair_decrypt(ciphertext, matrix)
                    st.success(f"Decrypted: {result}")
                except Exception as e:
                    st.error(f"Error: {e}")
                    
        elif cipher_type == "Hill Cipher":
            st.info("Using matrix [[1,2],[3,5]] (invertible mod 36)")
            if st.button("🔓 Decrypt Hill"):
                try:
                    key_matrix = np.array([[1, 2], [3, 5]])
                    result = hill_decrypt(ciphertext, key_matrix)
                    st.success(f"Decrypted: {result}")
                except Exception as e:
                    st.error(f"Error: {e}")
                    
        elif cipher_type == "Rail Fence Cipher":
            depth = st.number_input("Rail Depth:", min_value=2, max_value=10, value=3, key="decrypt_depth")
            if st.button("🔓 Decrypt Rail Fence"):
                try:
                    result = rail_fence_decrypt(ciphertext, depth)
                    st.success(f"Decrypted: {result}")
                except Exception as e:
                    st.error(f"Error: {e}")
                    
        elif cipher_type == "Row Transposition Cipher":
            key = st.text_input("Key (permutation):", value="3142", key="row_key")
            if st.button("🔓 Decrypt Row Transposition"):
                try:
                    result = row_trans_decrypt(ciphertext, key)
                    st.success(f"Decrypted: {result}")
                except Exception as e:
                    st.error(f"Error: {e}")
        
        st.markdown('</div>', unsafe_allow_html=True)

elif page == "Modern Cryptography":
    st.markdown('<h2>🔒 Modern Cryptography</h2>', unsafe_allow_html=True)
    
    modern_cipher = st.selectbox(
        "Select Modern Cipher",
        ["AES-128", "DES", "File Operations"]
    )
    
    if modern_cipher == "AES-128":
        st.markdown('<div class="cipher-section">', unsafe_allow_html=True)
        st.subheader("AES-128 Encryption")
        
        col1, col2 = st.columns(2)
        with col1:
            plaintext = st.text_area("Plaintext (hex format):", height=100, 
                                   value="48656c6c6f20576f726c64313233")  # "Hello World123" in hex
            key = st.text_input("Key (32 hex chars):", value="2b7e151628aed2a6abf7158809cf4f3c")
            
            if st.button("🔒 Encrypt AES"):
                try:
                    result = aes_encrypt(plaintext, key)
                    if 'error' in result:
                        st.error(result['error'])
                    else:
                        st.success(f"Ciphertext: {result['ciphertext']}")
                        st.info(f"Key: {result['key']}")
                except Exception as e:
                    st.error(f"Error: {e}")
        
        with col2:
            st.subheader("AES-128 Decryption")
            ciphertext = st.text_area("Ciphertext (hex format):", height=100)
            decrypt_key = st.text_input("Key (32 hex chars):", value="2b7e151628aed2a6abf7158809cf4f3c", key="aes_decrypt_key")
            
            if st.button("🔓 Decrypt AES"):
                try:
                    result = aes_decrypt(ciphertext, decrypt_key)
                    if 'error' in result:
                        st.error(result['error'])
                    else:
                        st.success(f"Plaintext: {result['plaintext']}")
                except Exception as e:
                    st.error(f"Error: {e}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif modern_cipher == "DES":
        st.markdown('<div class="cipher-section">', unsafe_allow_html=True)
        st.info("✅ DES now supports text of any length with proper multi-block handling!")
        
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("DES Encryption")
            plaintext = st.text_area("Plaintext:", height=100, 
                                   value="CyberSecurity2024!@#$%^&*()_+AdvancedEncryptionStandard")
            key = st.text_input("Key (16 hex chars):", value="A1B2C3D4E5F60708")
            
            if st.button("🔒 Encrypt DES"):
                try:
                    result = des_encrypt(plaintext, key)
                    if 'error' in result:
                        st.error(result['error'])
                    else:
                        st.success(f"Ciphertext: {result['ciphertext']}")
                        st.info(f"Key: {result['key']}")
                        st.info(f"Blocks: {len(plaintext) // 8 + (1 if len(plaintext) % 8 else 0)} DES blocks")
                except Exception as e:
                    st.error(f"Error: {e}")
        
        with col2:
            st.subheader("DES Decryption")
            ciphertext = st.text_area("Ciphertext (hex format):", height=100)
            decrypt_key = st.text_input("Key (16 hex chars):", value="A1B2C3D4E5F60708", key="des_decrypt_key")
            
            if st.button("🔓 Decrypt DES"):
                try:
                    result = des_decrypt(ciphertext, decrypt_key)
                    if 'error' in result:
                        st.error(result['error'])
                    else:
                        st.success(f"Plaintext: {result['plaintext']}")
                except Exception as e:
                    st.error(f"Error: {e}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif modern_cipher == "File Operations":
        st.markdown('<div class="cipher-section">', unsafe_allow_html=True)
        st.subheader("📁 File Encryption/Decryption")
        
        uploaded_file = st.file_uploader("Choose a file", type=None)
        algorithm = st.selectbox("Algorithm:", ["AES-128", "DES"])
        file_key = st.text_input("Key:", type="password")
        
        if uploaded_file is not None:
            file_details = {
                "Filename": uploaded_file.name,
                "Type": uploaded_file.type,
                "Size": f"{uploaded_file.size} bytes"
            }
            st.json(file_details)
            
            if st.button("🔒 Encrypt File"):
                if not file_key:
                    st.error("Please enter a key")
                else:
                    try:
                        file_data = uploaded_file.read()
                        if algorithm == "AES-128":
                            # Convert key to 32 bytes for AES
                            key_bytes = hashlib.sha256(file_key.encode()).digest()
                            cipher = AES.new(key_bytes, AES.MODE_CBC)
                            iv = cipher.iv
                            padded_data = pad(file_data, AES.block_size)
                            encrypted_data = cipher.encrypt(padded_data)
                            # Combine IV and encrypted data
                            combined = iv + encrypted_data
                            encoded = base64.b64encode(combined).decode('utf-8')
                            st.download_button("Download Encrypted File", encoded, 
                                             f"encrypted_{uploaded_file.name}", "text/plain")
                        elif algorithm == "DES":
                            # Convert key to 8 bytes for DES
                            key_bytes = hashlib.md5(file_key.encode()).digest()[:8]
                            cipher = DES.new(key_bytes, DES.MODE_ECB)
                            padded_data = pad(file_data, DES.block_size)
                            encrypted_data = cipher.encrypt(padded_data)
                            encoded = base64.b64encode(encrypted_data).decode('utf-8')
                            st.download_button("Download Encrypted File", encoded,
                                             f"encrypted_{uploaded_file.name}", "text/plain")
                    except Exception as e:
                        st.error(f"Error: {e}")
            
            if st.button("🔓 Decrypt File"):
                if not file_key:
                    st.error("Please enter a key")
                else:
                    try:
                        file_data = uploaded_file.read()
                        decoded = base64.b64decode(file_data)
                        if algorithm == "AES-128":
                            # Extract IV and encrypted data
                            iv = decoded[:16]
                            encrypted_data = decoded[16:]
                            key_bytes = hashlib.sha256(file_key.encode()).digest()
                            cipher = AES.new(key_bytes, AES.MODE_CBC, iv)
                            decrypted_data = unpad(cipher.decrypt(encrypted_data), AES.block_size)
                            st.download_button("Download Decrypted File", decrypted_data,
                                             f"decrypted_{uploaded_file.name}", "application/octet-stream")
                        elif algorithm == "DES":
                            key_bytes = hashlib.md5(file_key.encode()).digest()[:8]
                            cipher = DES.new(key_bytes, DES.MODE_ECB)
                            decrypted_data = unpad(cipher.decrypt(decoded), DES.block_size)
                            st.download_button("Download Decrypted File", decrypted_data,
                                             f"decrypted_{uploaded_file.name}", "application/octet-stream")
                    except Exception as e:
                        st.error(f"Error: {e}")
        
        st.markdown('</div>', unsafe_allow_html=True)

elif page == "Key Exchange":
    st.markdown('<h2>🔑 Diffie-Hellman Key Exchange</h2>', unsafe_allow_html=True)
    
    st.markdown('<div class="cipher-section">', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🔢 Parameters")
        prime = st.text_input("Prime Number (p):", value="23")
        primitive_root = st.text_input("Primitive Root (g):", value="5")
        
        st.subheader("👤 Alice")
        alice_private = st.text_input("Alice's Private Key:", value="6")
        
        st.subheader("👤 Bob")
        bob_private = st.text_input("Bob's Private Key:", value="15")
        
        if st.button("🔄 Calculate Key Exchange"):
            try:
                result = diffie_hellman_key_exchange(int(prime), int(primitive_root), 
                                                   int(alice_private), int(bob_private))
                
                if 'error' in result:
                    st.error(result['error'])
                else:
                    st.success("Key Exchange Successful!")
                    
                    st.markdown("### 📊 Results")
                    
                    st.markdown("**Alice's Calculations:**")
                    st.code(f"A = g^a mod p = {primitive_root}^{alice_private} mod {prime} = {result['alice_public']}")
                    st.code(f"Shared Secret = B^a mod p = {result['bob_public']}^{alice_private} mod {prime} = {result['shared_secret']}")
                    
                    st.markdown("**Bob's Calculations:**")
                    st.code(f"B = g^b mod p = {primitive_root}^{bob_private} mod {prime} = {result['bob_public']}")
                    st.code(f"Shared Secret = A^b mod p = {result['alice_public']}^{bob_private} mod {prime} = {result['shared_secret']}")
                    
                    st.markdown("**🔐 Shared Secret:**")
                    st.success(f"Both Alice and Bob have the same shared secret: {result['shared_secret']}")
                    
            except ValueError as e:
                st.error(f"Error: {e}")
            except Exception as e:
                st.error(f"Error: {e}")
    
    with col2:
        st.subheader("📚 How Diffie-Hellman Works")
        st.markdown("""
        1. **Public Parameters**: Alice and Bob agree on a prime number (p) and primitive root (g)
        2. **Private Keys**: Each chooses a secret private key (a for Alice, b for Bob)
        3. **Public Keys**: Each calculates their public key:
           - Alice: A = g^a mod p
           - Bob: B = g^b mod p
        4. **Exchange**: They share public keys over insecure channel
        5. **Shared Secret**: Each calculates the shared secret:
           - Alice: s = B^a mod p
           - Bob: s = A^b mod p
        6. **Security**: Eavesdroppers can't compute the private keys from public keys
        """)
        
        st.subheader("🔍 Verification")
        st.info("Both calculations should yield the same shared secret, proving the algorithm works!")
    
    st.markdown('</div>', unsafe_allow_html=True)

elif page == "About":
    st.markdown('<h2>ℹ️ About This Application</h2>', unsafe_allow_html=True)
    
    st.markdown('<div class="cipher-section">', unsafe_allow_html=True)
    st.subheader("🎯 Features")
    
    features = {
        "Classical Ciphers": "7 classical algorithms with full number support",
        "Modern Cryptography": "AES-128 and DES with proper block handling",
        "Key Exchange": "Step-by-step Diffie-Hellman demonstration",
        "File Operations": "Encrypt/decrypt files with AES or DES",
        "Number Support": "All classical ciphers work with letters AND numbers",
        "Error Handling": "Comprehensive validation and user-friendly error messages",
        "Educational": "Step-by-step calculations for learning"
    }
    
    for feature, description in features.items():
        st.markdown(f"**✅ {feature}**: {description}")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="cipher-section">', unsafe_allow_html=True)
    st.subheader("🔧 Technical Details")
    
    st.markdown("""
    - **Framework**: Streamlit for modern web interface
    - **Libraries**: PyCryptodome for modern cryptography, NumPy for matrix operations
    - **Classical Ciphers**: All support alphanumeric input (A-Z, 0-9)
    - **Modern Ciphers**: Industry-standard implementations
    - **Security**: Educational purposes only - not for production use
    """)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="cipher-section">', unsafe_allow_html=True)
    st.subheader("📖 Usage Instructions")
    
    st.markdown("""
    1. **Select Algorithm**: Choose from the sidebar navigation
    2. **Enter Input**: Provide plaintext/ciphertext and required parameters
    3. **Encrypt/Decrypt**: Click the respective buttons
    4. **View Results**: See the output and any intermediate steps
    5. **File Operations**: Upload files for encryption/decryption
    6. **Key Exchange**: Enter parameters to see step-by-step calculations
    """)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown('<div style="text-align: center; color: #666;">🔐 Advanced Cryptography Suite - Educational Implementation</div>', unsafe_allow_html=True)
