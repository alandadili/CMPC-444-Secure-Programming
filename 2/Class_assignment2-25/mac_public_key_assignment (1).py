import rsa

# Generate Public (PUa) and Private (PRa) keys
(pub_key, priv_key) = rsa.newkeys(2048)
print("RSA key pair generated (2048-bit).\n")

# Define message (in bytes)
message = b"Hello, this is a digitally signed message!"
print(f"Message: {message.decode()}\n")

# Generate signature: Message -> Hash -> Encrypt with PRa
signature = rsa.sign(message, priv_key, 'SHA-256')
print(f"Signature (first 32 bytes): {signature[:32].hex()}...\n")

# Receiver-side: Hash the message, Decrypt signature with PUa, then Compare
try:
    hash_method = rsa.verify(message, signature, pub_key)
    print(f" Success! Signature verified using {hash_method}\n")
except rsa.VerificationError:
    print(" Failure: Signature is invalid or message was altered!\n")

# ---- Repeat with modified message ----
print("=" * 55)
print("Repeating with a MODIFIED message after generating signature...")
print("=" * 55 + "\n")

# Generate signature on original message
original_message = b"Hello, this is a digitally signed message!"
signature2 = rsa.sign(original_message, priv_key, 'SHA-256')

# Modify message AFTER generating signature
modified_message = b"Hello, this is a TAMPERED message!"
print(f"Modified Message: {modified_message.decode()}\n")

# Receiver attempts to verify modified message with original signature
try:
    hash_method2 = rsa.verify(modified_message, signature2, pub_key)
    print(f" Success! Signature verified using {hash_method2}")
except rsa.VerificationError:
    print(" Failure: Signature is invalid or message was altered!")
