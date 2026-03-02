import random
import math

def is_prime(n):
    """Check if a number is prime using trial division."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def generate_prime(a, b):
    """Generate a random prime number with digit count between a and b (inclusive)."""
    low  = 10 ** (a - 1)   # smallest a-digit number
    high = 10 **  b - 1    # largest  b-digit number

    candidates = list(range(low, high + 1))
    random.shuffle(candidates)

    for n in candidates:
        if is_prime(n):
            return n

    raise ValueError(f"No prime found in range [{low}, {high}]")


def find_e(m):
    """Return the first e > 1 that is co-prime with m (gcd(e, m) == 1)."""
    for e in range(2, m):
        if math.gcd(e, m) == 1:
            return e
    raise ValueError("No valid e found.")


def find_d(e, m):
    """Return the first d > 0 such that (d * e) % m == 1 (modular inverse)."""
    for d in range(1, m):
        if (d * e) % m == 1:
            return d
    raise ValueError("No valid d found.")


def encrypt(plaintext, e, n):
    """Encrypt a string: each character → ASCII → C = M^e mod n."""
    return [pow(ord(ch), e, n) for ch in plaintext]


def decrypt(ciphertext, d, n):
    """Decrypt a list of integers → M = C^d mod n → character."""
    return ''.join(chr(pow(c, d, n)) for c in ciphertext)

def run_rsa(a, b, message):
    print("=" * 55)
    print("           RSA ALGORITHM IMPLEMENTATION")
    print("=" * 55)
    print(f"\nPrime digit range : {a} to {b} digits")

    p = generate_prime(a, b)
    q = generate_prime(a, b)
    while q == p:                          
        q = generate_prime(a, b)

    print(f"\nStep 1 : Generate Primes")
    print(f"   p = {p}")
    print(f"   q = {q}")

    # Euler's totient
    n = p * q
    m = (p - 1) * (q - 1)                 

    print(f"\nStep 2 : Compute n and φ(n)")
    print(f"   n = p × q          = {n}")
    print(f"   φ(n) = (p-1)(q-1) = {m}")

    
    e = find_e(m)

    print(f"\nStep 3 : Find Public Exponent e")
    print(f"   First e where gcd(e, φ(n)) = 1 : e = {e}")
    print(f"   Verify gcd({e}, {m}) = {math.gcd(e, m)}")

    
    d = find_d(e, m)

    print(f"\nStep 4 : Find Private Exponent d")
    print(f"   First d where (d × e) mod φ(n) = 1 : d = {d}")
    print(f"   Verify ({d} × {e}) mod {m} = {(d * e) % m}")

    
    print(f"\nStep 5 : Keys")
    print(f"   Public  Key : (e={e},  n={n})")
    print(f"   Private Key : (d={d}, n={n})")

    
    cipher = encrypt(message, e, n)
    print(f"\nStep 6 : Encryption")
    print(f"   Plaintext  : {message}")
    print(f"   Ciphertext : {cipher}")

    
    recovered = decrypt(cipher, d, n)
    print(f"\nStep 7 : Decryption")
    print(f"   Recovered  : {recovered}")

    print(f"\n{'=' * 55}")
    print(f"  Match : {'✓ SUCCESS' if recovered == message else '✗ FAILED'}")
    print("=" * 55)




if __name__ == "__main__":
    # Digit range for p and q
    a = 1   # minimum digits
    b = 2   # maximum digits

    message = "HELLO"

    run_rsa(a, b, message)