import random
import math

def is_prime(n):
    """Check if a number is prime"""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    w = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += w
        w = 6 - w
    return True

def is_primitive_root(g, p):
    """Check if g is a primitive root modulo p"""
    if not is_prime(p):
        return False
    
    # Calculate φ(p) = p-1 for prime p
    phi = p - 1
    
    # Find prime factors of φ(p)
    prime_factors = set()
    n = phi
    i = 2
    while i * i <= n:
        if n % i == 0:
            prime_factors.add(i)
            while n % i == 0:
                n //= i
        i += 1
    if n > 1:
        prime_factors.add(n)
    
    # Check for each prime factor
    for factor in prime_factors:
        if pow(g, phi // factor, p) == 1:
            return False
    
    return True

def diffie_hellman_key_exchange(p=None, g=None, private_a=None, private_b=None):
    """
    Perform Diffie-Hellman key exchange
    Returns all intermediate values and final shared secret
    """
    try:
        # Use default values if not provided
        if p is None:
            p = 23  # Small prime for demonstration
        if g is None:
            g = 5   # Primitive root of 23
        
        # Validate inputs
        if not is_prime(p):
            raise ValueError("p must be a prime number")
        
        if not is_primitive_root(g, p):
            raise ValueError(f"{g} is not a primitive root modulo {p}")
        
        # Generate private keys if not provided
        if private_a is None:
            private_a = random.randint(2, p - 2)
        if private_b is None:
            private_b = random.randint(2, p - 2)
        
        # Calculate public keys
        public_a = pow(g, private_a, p)  # A = g^a mod p
        public_b = pow(g, private_b, p)  # B = g^b mod p
        
        # Calculate shared secrets
        shared_secret_a = pow(public_b, private_a, p)  # K = B^a mod p
        shared_secret_b = pow(public_a, private_b, p)  # K = A^b mod p
        
        # Verify both shared secrets are equal
        assert shared_secret_a == shared_secret_b, "Shared secrets don't match!"
        
        return {
            'p': p,
            'g': g,
            'private_a': private_a,
            'private_b': private_b,
            'public_a': public_a,
            'public_b': public_b,
            'shared_secret': shared_secret_a,
            'verification': 'SUCCESS - Both parties derived the same shared secret'
        }
    except Exception as e:
        return {'error': str(e)}

def show_calculation_steps(result):
    """Show detailed calculation steps"""
    if 'error' in result:
        return result
    
    steps = []
    steps.append(f"Step 1: Choose prime p = {result['p']}")
    steps.append(f"Step 2: Choose primitive root g = {result['g']}")
    steps.append(f"Step 3: Alice chooses private key a = {result['private_a']}")
    steps.append(f"Step 4: Bob chooses private key b = {result['private_b']}")
    steps.append(f"Step 5: Alice calculates public key A = g^a mod p = {result['g']}^{result['private_a']} mod {result['p']} = {result['public_a']}")
    steps.append(f"Step 6: Bob calculates public key B = g^b mod p = {result['g']}^{result['private_b']} mod {result['p']} = {result['public_b']}")
    steps.append(f"Step 7: Alice calculates shared secret K = B^a mod p = {result['public_b']}^{result['private_a']} mod {result['p']} = {result['shared_secret']}")
    steps.append(f"Step 8: Bob calculates shared secret K = A^b mod p = {result['public_a']}^{result['private_b']} mod {result['p']} = {result['shared_secret']}")
    steps.append(f"Step 9: Both parties have the same shared secret: {result['shared_secret']}")
    
    return {'steps': steps}

def get_common_primes():
    """Return some commonly used prime numbers for DH"""
    return {
        'small': {'p': 23, 'g': 5},
        'medium': {'p': 101, 'g': 2},
        'large': {'p': 104729, 'g': 2}
    }

# Interactive usage
if __name__ == "__main__":
    print("=== Diffie-Hellman Key Exchange ===")
    
    # Get input from user
    print("\nChoose option:")
    print("1. Use default values (p=23, g=5)")
    print("2. Use medium values (p=101, g=2)") 
    print("3. Enter custom values")
    
    choice = input("Enter choice (1-3): ").strip()
    
    if choice == '1':
        common = get_common_primes()['small']
        p, g = common['p'], common['g']
    elif choice == '2':
        common = get_common_primes()['medium']
        p, g = common['p'], common['g']
    else:
        p = int(input("Enter prime number p: "))
        g = int(input("Enter primitive root g: "))
    
    # Optional: enter private keys
    use_custom_private = input("Enter custom private keys? (y/n): ").strip().lower()
    
    if use_custom_private == 'y':
        private_a = int(input(f"Enter Alice's private key (2-{p-2}): "))
        private_b = int(input(f"Enter Bob's private key (2-{p-2}): "))
        result = diffie_hellman_key_exchange(p, g, private_a, private_b)
    else:
        result = diffie_hellman_key_exchange(p, g)
    
    if 'error' in result:
        print(f"Error: {result['error']}")
    else:
        print(f"\n=== Diffie-Hellman Key Exchange Results ===")
        print(f"Public Parameters:")
        print(f"  Prime (p): {result['p']}")
        print(f"  Generator (g): {result['g']}")
        
        print(f"\nPrivate Keys:")
        print(f"  Alice's private key (a): {result['private_a']}")
        print(f"  Bob's private key (b): {result['private_b']}")
        
        print(f"\nPublic Keys:")
        print(f"  Alice's public key (A): {result['public_a']}")
        print(f"  Bob's public key (B): {result['public_b']}")
        
        print(f"\nShared Secret:")
        print(f"  Shared secret (K): {result['shared_secret']}")
        print(f"  Verification: {result['verification']}")
        
        # Show calculation steps
        steps = show_calculation_steps(result)
        print(f"\n=== Calculation Steps ===")
        for step in steps['steps']:
            print(step)
