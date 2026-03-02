import random
#pip install sympy
from sympy.ntheory.generate import randprime
from sympy.ntheory import primitive_root

def diffie_hellman():
    
    low  = 10**9          
    high = 10**15 - 1     
    p = randprime(low, high)
    print(f"Prime p        : {p}  ({len(str(p))} digits)")

    
    g = primitive_root(p)
    print(f"Generator g    : {g}")

    
    alice_private = random.randint(2, p - 1)
    bob_private   = random.randint(2, p - 1)
    print(f"Alice's secret : {alice_private}")
    print(f"Bob's secret   : {bob_private}")

    
    alice_public = pow(g, alice_private, p)   
    bob_public   = pow(g, bob_private,   p) 
    print(f"Alice's public : {alice_public}")
    print(f"Bob's public   : {bob_public}")

    
    alice_shared = pow(bob_public,   alice_private, p)  
    bob_shared   = pow(alice_public, bob_private,   p)  

    print(f"\nAlice's shared secret : {alice_shared}")
    print(f"Bob's shared secret   : {bob_shared}")
    print(f"Secrets match         : {alice_shared == bob_shared}")

if __name__ == "__main__":
    diffie_hellman()