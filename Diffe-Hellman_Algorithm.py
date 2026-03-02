# pip install sympy
from sympy.ntheory import isprime, is_primitive_root
import random
p = 23
g = 5 

if isprime(p) and is_primitive_root(g, p):
    alice_private = random.randint(2, p - 2)
    bob_private = random.randint(2, p - 2)

    #Public
    alice_public = pow(g, alice_private, p)
    bob_public = pow(g, bob_private, p)

    #Shared secrets
    alice_secret = pow(bob_public, alice_private, p)
    bob_secret = pow(alice_public, bob_private, p)

    print("Alice public value:", alice_public)
    print("Bob public value:", bob_public)

    if alice_secret == bob_secret:
        print("\nSuccess! Both parties share the same secret key.")
        print("Shared Secret:", alice_secret)
    else:
        print("Key exchange failed.")

else:
    print("Invalid parameters: p must be prime and g must be a primitive root.")
