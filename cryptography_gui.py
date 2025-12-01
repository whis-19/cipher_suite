import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext, font
import os
import sys
import hashlib
import binascii

# Import all cipher modules
from caesar_cipher import caesar_encrypt, caesar_decrypt
from affine_cipher import affine_encrypt, affine_decrypt
from vigenere_cipher import vigenere_encrypt, vigenere_decrypt
from playfair_cipher import playfair_encrypt, playfair_decrypt, generate_playfair_matrix
from hill_cipher import hill_encrypt, hill_decrypt
from rail_fence_cipher import rail_fence_encrypt, rail_fence_decrypt
from row_transposition_cipher import row_trans_encrypt, row_trans_decrypt
from aes_cipher import aes_encrypt, aes_decrypt
from des_cipher import des_encrypt, des_decrypt

# Import crypto libraries for file operations
from Crypto.Cipher import AES, DES
from Crypto.Util.Padding import pad, unpad
from diffie_hellman import diffie_hellman_key_exchange, show_calculation_steps

class CryptographyGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Cryptography Application")
        self.root.geometry("1000x750")
        self.root.configure(bg='#2b2b2b')
        
        # Configure modern dark theme style
        self.setup_modern_style()
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=15, pady=15)
        
        # Create tabs
        self.create_classical_ciphers_tab()
        self.create_aes_tab()
        self.create_des_tab()
        self.create_diffie_hellman_tab()
        self.create_file_operations_tab()
        
    def setup_modern_style(self):
        """Setup modern dark theme styling"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure colors
        self.colors = {
            'bg': '#2b2b2b',
            'fg': '#ffffff',
            'button_bg': '#404040',
            'button_fg': '#ffffff',
            'button_hover': '#505050',
            'entry_bg': '#3c3c3c',
            'entry_fg': '#ffffff',
            'frame_bg': '#353535',
            'accent': '#0078d4',
            'success': '#107c10',
            'error': '#d13438',
            'warning': '#ff8c00'
        }
        
        # Configure styles
        style.configure('TNotebook', background=self.colors['bg'], borderwidth=0)
        style.configure('TNotebook.Tab', 
                       background=self.colors['button_bg'],
                       foreground=self.colors['button_fg'],
                       padding=[12, 8],
                       font=('Segoe UI', 10, 'bold'))
        style.map('TNotebook.Tab',
                 background=[('selected', self.colors['accent'])],
                 foreground=[('selected', self.colors['fg'])])
        
        style.configure('TFrame', background=self.colors['frame_bg'])
        style.configure('TLabelframe', 
                       background=self.colors['frame_bg'],
                       foreground=self.colors['fg'],
                       borderwidth=1,
                       relief='solid')
        style.configure('TLabelframe.Label', 
                       background=self.colors['frame_bg'],
                       foreground=self.colors['fg'],
                       font=('Segoe UI', 10, 'bold'))
        
        style.configure('TButton',
                       background=self.colors['button_bg'],
                       foreground=self.colors['button_fg'],
                       borderwidth=0,
                       focuscolor='none',
                       font=('Segoe UI', 10, 'bold'),
                       padding=[10, 6])
        style.map('TButton',
                 background=[('active', self.colors['button_hover'])],
                 foreground=[('active', self.colors['button_fg'])])
        
        style.configure('TEntry',
                       fieldbackground=self.colors['entry_bg'],
                       foreground=self.colors['entry_fg'],
                       borderwidth=1,
                       relief='solid',
                       insertcolor=self.colors['fg'])
        style.configure('TCombobox',
                       fieldbackground=self.colors['entry_bg'],
                       foreground=self.colors['entry_fg'],
                       borderwidth=1,
                       relief='solid')
        
        style.configure('TLabel',
                       background=self.colors['frame_bg'],
                       foreground=self.colors['fg'],
                       font=('Segoe UI', 10))
        
        # Configure custom fonts
        self.title_font = font.Font(family='Segoe UI', size=14, weight='bold')
        self.header_font = font.Font(family='Segoe UI', size=12, weight='bold')
        self.normal_font = font.Font(family='Segoe UI', size=10)
        self.small_font = font.Font(family='Segoe UI', size=9)
        
        # Predefined keys for file encryption
        self.predefined_keys = {
            'AES': 'MySecureAESKey1234567890ABCDEF',  # 32 chars (128 bits)
            'DES': 'MySecureKey'  # 8 chars (64 bits)
        }
        
    def create_classical_ciphers_tab(self):
        """Create tab for classical ciphers"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Classical Ciphers")
        
        # Cipher selection
        ttk.Label(frame, text="Select Cipher:", font=self.header_font).grid(row=0, column=0, padx=15, pady=15, sticky='w')
        
        self.cipher_var = tk.StringVar(value="Caesar")
        ciphers = ["Caesar", "Affine", "Vigenère", "Playfair", "Hill", "Rail Fence", "Row Transposition"]
        cipher_menu = ttk.Combobox(frame, textvariable=self.cipher_var, values=ciphers, state='readonly', width=25)
        cipher_menu.grid(row=0, column=1, padx=15, pady=15, sticky='w')
        cipher_menu.bind('<<ComboboxSelected>>', self.update_cipher_inputs)
        
        # Style the combobox to make it more prominent
        cipher_menu.configure(font=('Segoe UI', 11, 'bold'))
        style = ttk.Style()
        style.configure('Custom.TCombobox',
                       fieldbackground=self.colors['accent'],
                       foreground=self.colors['fg'],
                       borderwidth=2,
                       relief='solid',
                       arrowcolor=self.colors['fg'])
        cipher_menu.configure(style='Custom.TCombobox')
        
        # Input fields
        ttk.Label(frame, text="Plaintext (supports letters & numbers):", font=self.normal_font).grid(row=1, column=0, padx=15, pady=10, sticky='nw')
        self.classical_plaintext = self.create_styled_text(frame, width=60, height=5)
        self.classical_plaintext.grid(row=1, column=1, columnspan=2, padx=15, pady=10)
        
        # Dynamic key inputs frame
        self.key_frame = ttk.LabelFrame(frame, text="Key Parameters", padding=15)
        self.key_frame.grid(row=2, column=0, columnspan=3, padx=15, pady=15, sticky='ew')
        
        # Buttons
        button_frame = ttk.Frame(frame)
        button_frame.grid(row=3, column=0, columnspan=3, pady=15)
        
        self.create_styled_button(button_frame, "Encrypt", self.encrypt_classical, self.colors['accent']).pack(side='left', padx=8)
        self.create_styled_button(button_frame, "Decrypt", self.decrypt_classical, self.colors['success']).pack(side='left', padx=8)
        self.create_styled_button(button_frame, "Clear", self.clear_classical, self.colors['warning']).pack(side='left', padx=8)
        
        # Output
        ttk.Label(frame, text="Ciphertext:", font=self.normal_font).grid(row=4, column=0, padx=15, pady=10, sticky='nw')
        self.classical_ciphertext = self.create_styled_text(frame, width=60, height=5)
        self.classical_ciphertext.grid(row=4, column=1, columnspan=2, padx=15, pady=10)
        
        ttk.Label(frame, text="Decrypted Text:", font=self.normal_font).grid(row=5, column=0, padx=15, pady=10, sticky='nw')
        self.classical_decrypted = self.create_styled_text(frame, width=60, height=5)
        self.classical_decrypted.grid(row=5, column=1, columnspan=2, padx=15, pady=10)
        
        # Initialize cipher inputs
        self.update_cipher_inputs()
        
    def create_styled_text(self, parent, width, height):
        """Create a styled text widget with dark theme"""
        text_widget = tk.Text(parent, width=width, height=height,
                             bg=self.colors['entry_bg'],
                             fg=self.colors['entry_fg'],
                             insertbackground=self.colors['fg'],
                             relief='solid',
                             borderwidth=1,
                             font=self.normal_font,
                             padx=8,
                             pady=6)
        return text_widget
        
    def create_styled_button(self, parent, text, command, color=None):
        """Create a styled button with custom color"""
        if color is None:
            color = self.colors['button_bg']
            
        btn = tk.Button(parent, text=text, command=command,
                       bg=color,
                       fg=self.colors['button_fg'],
                       font=('Segoe UI', 10, 'bold'),
                       relief='flat',
                       borderwidth=0,
                       padx=15,
                       pady=8,
                       cursor='hand2')
        
        # Add hover effect
        def on_enter(e):
            btn['bg'] = self.lighten_color(color, 20)
            
        def on_leave(e):
            btn['bg'] = color
            
        btn.bind('<Enter>', on_enter)
        btn.bind('<Leave>', on_leave)
        
        return btn
        
    def lighten_color(self, color, percent):
        """Lighten a color by a percentage"""
        color = color.lstrip('#')
        rgb = tuple(int(color[i:i+2], 16) for i in (0, 2, 4))
        lighter_rgb = tuple(min(255, int(c + (255 - c) * percent / 100)) for c in rgb)
        return '#%02x%02x%02x' % lighter_rgb
        
    def create_aes_tab(self):
        """Create AES tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="AES")
        
        # Input fields
        ttk.Label(frame, text="Plaintext:", font=self.normal_font).grid(row=0, column=0, padx=15, pady=15, sticky='nw')
        self.aes_plaintext = self.create_styled_text(frame, width=70, height=6)
        self.aes_plaintext.grid(row=0, column=1, padx=15, pady=15)
        
        ttk.Label(frame, text="Key (hex, 32 chars or leave empty for random):", font=self.normal_font).grid(row=1, column=0, padx=15, pady=10, sticky='nw')
        self.aes_key = ttk.Entry(frame, width=70)
        self.aes_key.grid(row=1, column=1, padx=15, pady=10, sticky='ew')
        
        # Buttons
        button_frame = ttk.Frame(frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=15)
        
        self.create_styled_button(button_frame, "Encrypt", self.encrypt_aes, self.colors['accent']).pack(side='left', padx=8)
        self.create_styled_button(button_frame, "Decrypt", self.decrypt_aes, self.colors['success']).pack(side='left', padx=8)
        self.create_styled_button(button_frame, "Clear", self.clear_aes, self.colors['warning']).pack(side='left', padx=8)
        
        # Output
        ttk.Label(frame, text="Key (hex):", font=self.normal_font).grid(row=3, column=0, padx=15, pady=10, sticky='nw')
        self.aes_key_output = self.create_styled_text(frame, width=70, height=2)
        self.aes_key_output.grid(row=3, column=1, padx=15, pady=10)
        
        ttk.Label(frame, text="Ciphertext (hex):", font=self.normal_font).grid(row=4, column=0, padx=15, pady=10, sticky='nw')
        self.aes_ciphertext = self.create_styled_text(frame, width=70, height=3)
        self.aes_ciphertext.grid(row=4, column=1, padx=15, pady=10)
        
        ttk.Label(frame, text="Decrypted Text:", font=self.normal_font).grid(row=5, column=0, padx=15, pady=10, sticky='nw')
        self.aes_decrypted = self.create_styled_text(frame, width=70, height=3)
        self.aes_decrypted.grid(row=5, column=1, padx=15, pady=10)
        
    def create_des_tab(self):
        """Create DES tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="DES")
        
        # Input fields
        ttk.Label(frame, text="Plaintext (max 8 chars):", font=self.normal_font).grid(row=0, column=0, padx=15, pady=15, sticky='nw')
        self.des_plaintext = ttk.Entry(frame, width=70)
        self.des_plaintext.grid(row=0, column=1, padx=15, pady=15, sticky='ew')
        
        ttk.Label(frame, text="Key (hex, 16 chars or leave empty for default):", font=self.normal_font).grid(row=1, column=0, padx=15, pady=10, sticky='nw')
        self.des_key = ttk.Entry(frame, width=70)
        self.des_key.grid(row=1, column=1, padx=15, pady=10, sticky='ew')
        
        # Buttons
        button_frame = ttk.Frame(frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=15)
        
        self.create_styled_button(button_frame, "Encrypt", self.encrypt_des, self.colors['accent']).pack(side='left', padx=8)
        self.create_styled_button(button_frame, "Decrypt", self.decrypt_des, self.colors['success']).pack(side='left', padx=8)
        self.create_styled_button(button_frame, "Clear", self.clear_des, self.colors['warning']).pack(side='left', padx=8)
        
        # Output
        ttk.Label(frame, text="Key (hex):", font=self.normal_font).grid(row=3, column=0, padx=15, pady=10, sticky='nw')
        self.des_key_output = ttk.Entry(frame, width=70)
        self.des_key_output.grid(row=3, column=1, padx=15, pady=10, sticky='ew')
        
        ttk.Label(frame, text="Ciphertext (hex):", font=self.normal_font).grid(row=4, column=0, padx=15, pady=10, sticky='nw')
        self.des_ciphertext = ttk.Entry(frame, width=70)
        self.des_ciphertext.grid(row=4, column=1, padx=15, pady=10, sticky='ew')
        
        ttk.Label(frame, text="Decrypted Text:", font=self.normal_font).grid(row=5, column=0, padx=15, pady=10, sticky='nw')
        self.des_decrypted = ttk.Entry(frame, width=70)
        self.des_decrypted.grid(row=5, column=1, padx=15, pady=10, sticky='ew')
        
    def create_diffie_hellman_tab(self):
        """Create Diffie-Hellman tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="Diffie-Hellman")
        
        # Input fields
        ttk.Label(frame, text="Prime (p):", font=self.normal_font).grid(row=0, column=0, padx=15, pady=15, sticky='nw')
        self.dh_p = ttk.Entry(frame, width=25)
        self.dh_p.grid(row=0, column=1, padx=15, pady=15, sticky='w')
        self.dh_p.insert(0, "23")
        
        ttk.Label(frame, text="Generator (g):", font=self.normal_font).grid(row=1, column=0, padx=15, pady=10, sticky='nw')
        self.dh_g = ttk.Entry(frame, width=25)
        self.dh_g.grid(row=1, column=1, padx=15, pady=10, sticky='w')
        self.dh_g.insert(0, "5")
        
        ttk.Label(frame, text="Alice's Private Key (optional):", font=self.normal_font).grid(row=2, column=0, padx=15, pady=10, sticky='nw')
        self.dh_private_a = ttk.Entry(frame, width=25)
        self.dh_private_a.grid(row=2, column=1, padx=15, pady=10, sticky='w')
        
        ttk.Label(frame, text="Bob's Private Key (optional):", font=self.normal_font).grid(row=3, column=0, padx=15, pady=10, sticky='nw')
        self.dh_private_b = ttk.Entry(frame, width=25)
        self.dh_private_b.grid(row=3, column=1, padx=15, pady=10, sticky='w')
        
        # Buttons
        button_frame = ttk.Frame(frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=15)
        
        self.create_styled_button(button_frame, "Generate Keys", self.generate_dh_keys, self.colors['accent']).pack(side='left', padx=8)
        self.create_styled_button(button_frame, "Clear", self.clear_dh, self.colors['warning']).pack(side='left', padx=8)
        
        # Output
        ttk.Label(frame, text="Results:", font=self.header_font).grid(row=5, column=0, padx=15, pady=15, sticky='nw')
        self.dh_output = self.create_styled_text(frame, width=80, height=22)
        self.dh_output.grid(row=5, column=1, columnspan=2, padx=15, pady=15)
        
    def create_file_operations_tab(self):
        """Create file operations tab"""
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text="File Operations")
        
        # File selection
        ttk.Label(frame, text="Select File:", font=self.normal_font).grid(row=0, column=0, padx=15, pady=15, sticky='nw')
        self.file_path = ttk.Entry(frame, width=70)
        self.file_path.grid(row=0, column=1, padx=15, pady=15, sticky='ew')
        
        self.create_styled_button(frame, "Browse", self.browse_file, self.colors['accent']).grid(row=0, column=2, padx=15, pady=15)
        
        # Algorithm selection
        ttk.Label(frame, text="Algorithm:", font=self.normal_font).grid(row=1, column=0, padx=15, pady=10, sticky='nw')
        self.file_algo_var = tk.StringVar(value="AES")
        ttk.Combobox(frame, textvariable=self.file_algo_var, values=["AES", "DES"], state='readonly', width=25).grid(row=1, column=1, padx=15, pady=10, sticky='w')
        
        # Key input
        ttk.Label(frame, text="Key:", font=self.normal_font).grid(row=2, column=0, padx=15, pady=10, sticky='nw')
        self.file_key = ttk.Entry(frame, width=70)
        self.file_key.grid(row=2, column=1, padx=15, pady=10, sticky='ew')
        
        # Buttons
        button_frame = ttk.Frame(frame)
        button_frame.grid(row=3, column=0, columnspan=3, pady=15)
        
        self.create_styled_button(button_frame, "Encrypt File", self.encrypt_file, self.colors['accent']).pack(side='left', padx=8)
        self.create_styled_button(button_frame, "Decrypt File", self.decrypt_file, self.colors['success']).pack(side='left', padx=8)
        
        # Status
        ttk.Label(frame, text="Status:", font=self.normal_font).grid(row=4, column=0, padx=15, pady=15, sticky='nw')
        self.file_status = self.create_status_label(frame, "Ready")
        self.file_status.grid(row=4, column=1, padx=15, pady=15, sticky='w')
        
    def create_status_label(self, parent, text, status_type="success"):
        """Create a styled status label with color coding"""
        color = self.colors['success'] if status_type == "success" else self.colors['error']
        label = tk.Label(parent, text=text, 
                        bg=self.colors['frame_bg'],
                        fg=color,
                        font=('Segoe UI', 10, 'bold'),
                        padx=10,
                        pady=5)
        return label
        
    def update_status(self, label, text, status_type="success"):
        """Update status label with new text and color"""
        color = self.colors['success'] if status_type == "success" else self.colors['error']
        label.config(text=text, fg=color)
        
    def update_cipher_inputs(self, event=None):
        """Update key input fields based on selected cipher"""
        # Clear existing widgets
        for widget in self.key_frame.winfo_children():
            widget.destroy()
        
        cipher = self.cipher_var.get()
        
        if cipher == "Caesar":
            ttk.Label(self.key_frame, text="Shift Value:", font=self.normal_font).grid(row=0, column=0, padx=10, pady=10, sticky='w')
            self.caesar_shift = ttk.Entry(self.key_frame, width=25)
            self.caesar_shift.grid(row=0, column=1, padx=10, pady=10, sticky='w')
            self.caesar_shift.insert(0, "3")
            
        elif cipher == "Affine":
            ttk.Label(self.key_frame, text="Key a:", font=self.normal_font).grid(row=0, column=0, padx=10, pady=10, sticky='w')
            self.affine_a = ttk.Entry(self.key_frame, width=25)
            self.affine_a.grid(row=0, column=1, padx=10, pady=10, sticky='w')
            self.affine_a.insert(0, "5")
            
            ttk.Label(self.key_frame, text="Key b:", font=self.normal_font).grid(row=1, column=0, padx=10, pady=10, sticky='w')
            self.affine_b = ttk.Entry(self.key_frame, width=25)
            self.affine_b.grid(row=1, column=1, padx=10, pady=10, sticky='w')
            self.affine_b.insert(0, "8")
            
        elif cipher == "Vigenère":
            ttk.Label(self.key_frame, text="Keyword:", font=self.normal_font).grid(row=0, column=0, padx=10, pady=10, sticky='w')
            self.vigenere_key = ttk.Entry(self.key_frame, width=25)
            self.vigenere_key.grid(row=0, column=1, padx=10, pady=10, sticky='w')
            self.vigenere_key.insert(0, "KEY")
            
        elif cipher == "Playfair":
            ttk.Label(self.key_frame, text="Keyword:", font=self.normal_font).grid(row=0, column=0, padx=10, pady=10, sticky='w')
            self.playfair_key = ttk.Entry(self.key_frame, width=25)
            self.playfair_key.grid(row=0, column=1, padx=10, pady=10, sticky='w')
            self.playfair_key.insert(0, "PLAYFAIR")
            
        elif cipher == "Hill":
            ttk.Label(self.key_frame, text="Key Matrix (2x2):", font=self.normal_font).grid(row=0, column=0, padx=10, pady=10, sticky='w')
            self.hill_matrix = ttk.Entry(self.key_frame, width=30)
            self.hill_matrix.grid(row=0, column=1, padx=10, pady=10, sticky='w')
            self.hill_matrix.insert(0, "1,2,3,5")
            ttk.Label(self.key_frame, text="Format: a,b,c,d (comma-separated)", font=self.small_font).grid(row=1, column=0, columnspan=2, padx=10, pady=5, sticky='w')
            ttk.Label(self.key_frame, text="Default: [[1,2],[3,5]] if empty", font=self.small_font).grid(row=2, column=0, columnspan=2, padx=10, pady=5, sticky='w')
            
        elif cipher == "Rail Fence":
            ttk.Label(self.key_frame, text="Depth:", font=self.normal_font).grid(row=0, column=0, padx=10, pady=10, sticky='w')
            self.rail_depth = ttk.Entry(self.key_frame, width=25)
            self.rail_depth.grid(row=0, column=1, padx=10, pady=10, sticky='w')
            self.rail_depth.insert(0, "3")
            
        elif cipher == "Row Transposition":
            ttk.Label(self.key_frame, text="Key (e.g., 3142):", font=self.normal_font).grid(row=0, column=0, padx=10, pady=10, sticky='w')
            self.row_key = ttk.Entry(self.key_frame, width=25)
            self.row_key.grid(row=0, column=1, padx=10, pady=10, sticky='w')
            self.row_key.insert(0, "3142")
    
    def encrypt_classical(self):
        """Encrypt using selected classical cipher"""
        try:
            plaintext = self.classical_plaintext.get("1.0", tk.END).strip()
            if not plaintext:
                messagebox.showwarning("Input Error", "Please enter plaintext to encrypt")
                return
                
            cipher = self.cipher_var.get()
            
            if cipher == "Caesar":
                shift = int(self.caesar_shift.get())
                ciphertext = caesar_encrypt(plaintext, shift)
                
            elif cipher == "Affine":
                a = int(self.affine_a.get())
                b = int(self.affine_b.get())
                try:
                    ciphertext = affine_encrypt(plaintext, a, b)
                except ValueError as e:
                    messagebox.showerror("Key Error", str(e))
                    return
                
            elif cipher == "Vigenère":
                key = self.vigenere_key.get()
                if not key:
                    messagebox.showwarning("Input Error", "Please enter a keyword for Vigenère cipher")
                    return
                ciphertext = vigenere_encrypt(plaintext, key)
                
            elif cipher == "Playfair":
                key = self.playfair_key.get()
                if not key:
                    messagebox.showwarning("Input Error", "Please enter a keyword for Playfair cipher")
                    return
                matrix = generate_playfair_matrix(key)
                ciphertext = playfair_encrypt(plaintext, matrix)
                
            elif cipher == "Hill":
                import numpy as np
                matrix_input = self.hill_matrix.get().strip()
                
                if matrix_input:
                    try:
                        # Parse user input matrix
                        elements = [int(x.strip()) for x in matrix_input.split(',')]
                        if len(elements) != 4:
                            raise ValueError("Matrix must have exactly 4 elements")
                        key_matrix = np.array([[elements[0], elements[1]], [elements[2], elements[3]]])
                    except (ValueError, IndexError) as e:
                        messagebox.showerror("Input Error", f"Invalid matrix format. Use comma-separated numbers: {str(e)}")
                        return
                else:
                    # Use default matrix [[1, 2], [3, 5]]
                    key_matrix = np.array([[1, 2], [3, 5]])
                
                ciphertext = hill_encrypt(plaintext, key_matrix)
                
            elif cipher == "Rail Fence":
                depth = int(self.rail_depth.get())
                if depth < 2:
                    messagebox.showwarning("Input Error", "Rail fence depth must be at least 2")
                    return
                ciphertext = rail_fence_encrypt(plaintext, depth)
                
            elif cipher == "Row Transposition":
                key = self.row_key.get()
                if not key:
                    messagebox.showwarning("Input Error", "Please enter a key for Row Transposition cipher")
                    return
                ciphertext = row_trans_encrypt(plaintext, key)
            
            # Clear and display result
            self.classical_ciphertext.delete("1.0", tk.END)
            self.classical_ciphertext.insert("1.0", ciphertext)
            
            # Also clear decrypted text field for clarity
            self.classical_decrypted.delete("1.0", tk.END)
            
        except ValueError as e:
            messagebox.showerror("Input Error", f"Please enter valid numeric values: {str(e)}")
        except Exception as e:
            messagebox.showerror("Encryption Error", str(e))
    
    def decrypt_classical(self):
        """Decrypt using selected classical cipher"""
        try:
            ciphertext = self.classical_ciphertext.get("1.0", tk.END).strip()
            if not ciphertext:
                messagebox.showwarning("Input Error", "Please enter ciphertext to decrypt or encrypt first")
                return
                
            cipher = self.cipher_var.get()
            
            if cipher == "Caesar":
                shift = int(self.caesar_shift.get())
                decrypted = caesar_decrypt(ciphertext, shift)
                
            elif cipher == "Affine":
                a = int(self.affine_a.get())
                b = int(self.affine_b.get())
                try:
                    decrypted = affine_decrypt(ciphertext, a, b)
                except ValueError as e:
                    messagebox.showerror("Key Error", str(e))
                    return
                
            elif cipher == "Vigenère":
                key = self.vigenere_key.get()
                if not key:
                    messagebox.showwarning("Input Error", "Please enter a keyword for Vigenère cipher")
                    return
                decrypted = vigenere_decrypt(ciphertext, key)
                
            elif cipher == "Playfair":
                key = self.playfair_key.get()
                if not key:
                    messagebox.showwarning("Input Error", "Please enter a keyword for Playfair cipher")
                    return
                matrix = generate_playfair_matrix(key)
                decrypted = playfair_decrypt(ciphertext, matrix)
                
            elif cipher == "Hill":
                import numpy as np
                matrix_input = self.hill_matrix.get().strip()
                
                if matrix_input:
                    try:
                        # Parse user input matrix
                        elements = [int(x.strip()) for x in matrix_input.split(',')]
                        if len(elements) != 4:
                            raise ValueError("Matrix must have exactly 4 elements")
                        key_matrix = np.array([[elements[0], elements[1]], [elements[2], elements[3]]])
                    except (ValueError, IndexError) as e:
                        messagebox.showerror("Input Error", f"Invalid matrix format. Use comma-separated numbers: {str(e)}")
                        return
                else:
                    # Use default matrix [[1, 2], [3, 5]]
                    key_matrix = np.array([[1, 2], [3, 5]])
                
                decrypted = hill_decrypt(ciphertext, key_matrix)
                
            elif cipher == "Rail Fence":
                depth = int(self.rail_depth.get())
                if depth < 2:
                    messagebox.showwarning("Input Error", "Rail fence depth must be at least 2")
                    return
                decrypted = rail_fence_decrypt(ciphertext, depth)
                
            elif cipher == "Row Transposition":
                key = self.row_key.get()
                if not key:
                    messagebox.showwarning("Input Error", "Please enter a key for Row Transposition cipher")
                    return
                decrypted = row_trans_decrypt(ciphertext, key)
            
            # Display result
            self.classical_decrypted.delete("1.0", tk.END)
            self.classical_decrypted.insert("1.0", decrypted)
            
        except ValueError as e:
            messagebox.showerror("Input Error", f"Please enter valid numeric values: {str(e)}")
        except Exception as e:
            messagebox.showerror("Decryption Error", str(e))
    
    def clear_classical(self):
        """Clear classical cipher fields"""
        self.classical_plaintext.delete("1.0", tk.END)
        self.classical_ciphertext.delete("1.0", tk.END)
        self.classical_decrypted.delete("1.0", tk.END)
    
    def encrypt_aes(self):
        """Encrypt using AES"""
        try:
            plaintext = self.aes_plaintext.get("1.0", tk.END).strip()
            if not plaintext:
                messagebox.showwarning("Input Error", "Please enter plaintext to encrypt")
                return
                
            key_input = self.aes_key.get().strip()
            
            if key_input:
                if len(key_input) != 32:
                    messagebox.showwarning("Input Error", "AES key must be exactly 32 hex characters (128 bits)")
                    return
                result = aes_encrypt(plaintext, key_input)
            else:
                result = aes_encrypt(plaintext)
            
            if 'error' in result:
                messagebox.showerror("AES Error", result['error'])
            else:
                self.aes_key_output.delete("1.0", tk.END)
                self.aes_key_output.insert("1.0", result['key'])
                
                self.aes_ciphertext.delete("1.0", tk.END)
                self.aes_ciphertext.insert("1.0", result['ciphertext'])
                
                # Clear decrypted text for clarity
                self.aes_decrypted.delete("1.0", tk.END)
                
        except Exception as e:
            messagebox.showerror("AES Error", str(e))
    
    def decrypt_aes(self):
        """Decrypt using AES"""
        try:
            ciphertext = self.aes_ciphertext.get("1.0", tk.END).strip()
            key = self.aes_key_output.get("1.0", tk.END).strip()
            
            if not ciphertext or not key:
                messagebox.showerror("AES Error", "Please encrypt first or provide key and ciphertext")
                return
            
            result = aes_decrypt(ciphertext, key)
            
            if 'error' in result:
                messagebox.showerror("AES Error", result['error'])
            else:
                self.aes_decrypted.delete("1.0", tk.END)
                self.aes_decrypted.insert("1.0", result['plaintext'])
                
        except Exception as e:
            messagebox.showerror("AES Error", str(e))
    
    def clear_aes(self):
        """Clear AES fields"""
        self.aes_plaintext.delete("1.0", tk.END)
        self.aes_key.delete(0, tk.END)
        self.aes_key_output.delete("1.0", tk.END)
        self.aes_ciphertext.delete("1.0", tk.END)
        self.aes_decrypted.delete("1.0", tk.END)
    
    def encrypt_des(self):
        """Encrypt using DES"""
        try:
            plaintext = self.des_plaintext.get().strip()
            if not plaintext:
                messagebox.showwarning("Input Error", "Please enter plaintext to encrypt")
                return
                
            key_input = self.des_key.get().strip()
            
            if key_input:
                if len(key_input) != 16:
                    messagebox.showwarning("Input Error", "DES key must be exactly 16 hex characters (64 bits)")
                    return
                result = des_encrypt(plaintext, key_input)
            else:
                result = des_encrypt(plaintext)
            
            if 'error' in result:
                messagebox.showerror("DES Error", result['error'])
            else:
                self.des_key_output.delete(0, tk.END)
                self.des_key_output.insert(0, result['key'])
                
                self.des_ciphertext.delete(0, tk.END)
                self.des_ciphertext.insert(0, result['ciphertext'])
                
                # Clear decrypted text for clarity
                self.des_decrypted.delete(0, tk.END)
                
        except Exception as e:
            messagebox.showerror("DES Error", str(e))
    
    def decrypt_des(self):
        """Decrypt using DES"""
        try:
            ciphertext = self.des_ciphertext.get().strip()
            key = self.des_key_output.get().strip()
            
            if not ciphertext or not key:
                messagebox.showerror("DES Error", "Please encrypt first or provide key and ciphertext")
                return
            
            result = des_decrypt(ciphertext, key)
            
            if 'error' in result:
                messagebox.showerror("DES Error", result['error'])
            else:
                self.des_decrypted.delete(0, tk.END)
                self.des_decrypted.insert(0, result['plaintext'])
                
        except Exception as e:
            messagebox.showerror("DES Error", str(e))
    
    def clear_des(self):
        """Clear DES fields"""
        self.des_plaintext.delete(0, tk.END)
        self.des_key.delete(0, tk.END)
        self.des_key_output.delete(0, tk.END)
        self.des_ciphertext.delete(0, tk.END)
        self.des_decrypted.delete(0, tk.END)
    
    def generate_dh_keys(self):
        """Generate Diffie-Hellman keys"""
        try:
            p = int(self.dh_p.get()) if self.dh_p.get() else None
            g = int(self.dh_g.get()) if self.dh_g.get() else None
            private_a = int(self.dh_private_a.get()) if self.dh_private_a.get() else None
            private_b = int(self.dh_private_b.get()) if self.dh_private_b.get() else None
            
            result = diffie_hellman_key_exchange(p, g, private_a, private_b)
            
            if 'error' in result:
                messagebox.showerror("Diffie-Hellman Error", result['error'])
            else:
                self.dh_output.delete("1.0", tk.END)
                
                output = f"=== Diffie-Hellman Key Exchange Results ===\n\n"
                output += f"Public Parameters:\n"
                output += f"  Prime (p): {result['p']}\n"
                output += f"  Generator (g): {result['g']}\n\n"
                
                output += f"Private Keys:\n"
                output += f"  Alice's private key (a): {result['private_a']}\n"
                output += f"  Bob's private key (b): {result['private_b']}\n\n"
                
                output += f"Public Keys:\n"
                output += f"  Alice's public key (A): {result['public_a']}\n"
                output += f"  Bob's public key (B): {result['public_b']}\n\n"
                
                output += f"Shared Secret:\n"
                output += f"  Shared secret (K): {result['shared_secret']}\n"
                output += f"  Verification: {result['verification']}\n\n"
                
                # Add calculation steps
                steps = show_calculation_steps(result)
                output += "=== Calculation Steps ===\n"
                for step in steps['steps']:
                    output += step + "\n"
                
                self.dh_output.insert("1.0", output)
                
        except Exception as e:
            messagebox.showerror("Diffie-Hellman Error", str(e))
    
    def clear_dh(self):
        """Clear Diffie-Hellman fields"""
        self.dh_p.delete(0, tk.END)
        self.dh_g.delete(0, tk.END)
        self.dh_private_a.delete(0, tk.END)
        self.dh_private_b.delete(0, tk.END)
        self.dh_output.delete("1.0", tk.END)
    
    def browse_file(self):
        """Browse for file"""
        filename = filedialog.askopenfilename()
        if filename:
            self.file_path.delete(0, tk.END)
            self.file_path.insert(0, filename)
    
    def encrypt_file(self):
        """Encrypt file"""
        try:
            file_path = self.file_path.get()
            if not file_path or not os.path.exists(file_path):
                messagebox.showerror("File Error", "Please select a valid file")
                return
            
            key = self.file_key.get()
            algo = self.file_algo_var.get()
            
            if not key:
                # Use predefined key if no key provided
                key = self.predefined_keys.get(algo)
                if key:
                    self.update_status(self.file_status, f"Using predefined {algo} key", "success")
                else:
                    messagebox.showerror("Key Error", f"No predefined key available for {algo}")
                    return
            
            # Read file as binary
            with open(file_path, 'rb') as f:
                file_data = f.read()
            
            # Encrypt based on algorithm
            if algo == "AES":
                # Convert key to 32 bytes for AES
                key_bytes = hashlib.sha256(key.encode()).digest()
                cipher = AES.new(key_bytes, AES.MODE_CBC)
                iv = cipher.iv
                padded_data = pad(file_data, AES.block_size)
                encrypted_data = cipher.encrypt(padded_data)
                # Combine IV and encrypted data
                combined = iv + encrypted_data
                encrypted_hex = binascii.hexlify(combined).decode('utf-8')
            else:  # DES
                # Convert key to 8 bytes for DES
                key_bytes = hashlib.md5(key.encode()).digest()[:8]
                cipher = DES.new(key_bytes, DES.MODE_ECB)
                padded_data = pad(file_data, DES.block_size)
                encrypted_data = cipher.encrypt(padded_data)
                encrypted_hex = binascii.hexlify(encrypted_data).decode('utf-8')
            
            # Save encrypted file
            encrypted_path = file_path + ".enc"
            with open(encrypted_path, 'w') as f:
                f.write(encrypted_hex)
            
            self.update_status(self.file_status, f"File encrypted: {encrypted_path}", "success")
                
        except Exception as e:
            messagebox.showerror("File Encryption Error", str(e))
            self.update_status(self.file_status, "Error", "error")
    
    def decrypt_file(self):
        """Decrypt file"""
        try:
            file_path = self.file_path.get()
            if not file_path or not os.path.exists(file_path):
                messagebox.showerror("File Error", "Please select a valid file")
                return
            
            key = self.file_key.get()
            algo = self.file_algo_var.get()
            
            if not key:
                # Use predefined key if no key provided
                key = self.predefined_keys.get(algo)
                if key:
                    self.update_status(self.file_status, f"Using predefined {algo} key", "success")
                else:
                    messagebox.showerror("Key Error", f"No predefined key available for {algo}")
                    return
            
            # Read encrypted file
            with open(file_path, 'r') as f:
                encrypted_hex = f.read()
            
            # Convert hex back to bytes
            encrypted_data = binascii.unhexlify(encrypted_hex)
            
            # Decrypt based on algorithm
            if algo == "AES":
                # Convert key to 32 bytes for AES
                key_bytes = hashlib.sha256(key.encode()).digest()
                # Extract IV and encrypted data
                iv = encrypted_data[:16]
                ciphertext = encrypted_data[16:]
                cipher = AES.new(key_bytes, AES.MODE_CBC, iv)
                decrypted_data = unpad(cipher.decrypt(ciphertext), AES.block_size)
            else:  # DES
                # Convert key to 8 bytes for DES
                key_bytes = hashlib.md5(key.encode()).digest()[:8]
                cipher = DES.new(key_bytes, DES.MODE_ECB)
                decrypted_data = unpad(cipher.decrypt(encrypted_data), DES.block_size)
            
            # Save decrypted file
            if file_path.endswith('.enc'):
                decrypted_path = file_path[:-4] + "_decrypted"
            else:
                decrypted_path = file_path + "_decrypted"
            
            with open(decrypted_path, 'wb') as f:
                f.write(decrypted_data)
            
            self.update_status(self.file_status, f"File decrypted: {decrypted_path}", "success")
                
        except Exception as e:
            messagebox.showerror("File Decryption Error", str(e))
            self.update_status(self.file_status, "Error", "error")

def main():
    root = tk.Tk()
    app = CryptographyGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
