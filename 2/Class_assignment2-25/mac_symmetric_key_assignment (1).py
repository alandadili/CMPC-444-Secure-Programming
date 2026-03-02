from cryptography.fernet import Fernet
import hashlib

# Create Shared secret key K
K = Fernet.generate_key()
fernet = Fernet(K)
print(f"Shared Key K: {K.decode()}\n")

# Define message (in bytes)
message = b"Hello, this is a secure message!"

# Generate Hash at sender's end
hash_sender = hashlib.sha256(message).digest()
print(f"Sender's Hash: {hash_sender.hex()}")

# Encrypt Hash with key K
encrypted_hash = fernet.encrypt(hash_sender)
print(f"Encrypted Hash: {encrypted_hash.decode()}\n")

# Sender sends message + encrypted_hash
transmitted_message = message
transmitted_encrypted_hash = encrypted_hash

# Destination -> Recompute hash of the received message
hash_receiver = hashlib.sha256(transmitted_message).digest()
print(f"Receiver's Recomputed Hash: {hash_receiver.hex()}")

# Decrypt received hash with key K
decrypted_hash = fernet.decrypt(transmitted_encrypted_hash)
print(f"Decrypted Hash: {decrypted_hash.hex()}\n")

# Verify the integrity of message
if hash_receiver == decrypted_hash:
    print(" Integrity check PASSED: Message is authentic and unaltered.\n")
else:
    print(" Integrity check FAILED: Message has been tampered with!\n")

# ---- Repeat with modified message ----
print("=" * 55)
print("Repeating with a MODIFIED message after hash computation...")
print("=" * 55 + "\n")

# Compute hash at sender's side on original message
hash_sender2 = hashlib.sha256(message).digest()
encrypted_hash2 = fernet.encrypt(hash_sender2)

# Modify message AFTER computing hash
modified_message = b"Hello, this is a TAMPERED message!"
print(f"Modified Message: {modified_message}")

# Destination -> Recompute hash of the modified message
hash_receiver2 = hashlib.sha256(modified_message).digest()
print(f"Receiver's Recomputed Hash: {hash_receiver2.hex()}")

# Decrypt received hash with key K
decrypted_hash2 = fernet.decrypt(encrypted_hash2)
print(f"Decrypted (Original) Hash:  {decrypted_hash2.hex()}\n")

# Verify integrity
if hash_receiver2 == decrypted_hash2:
    print(" Integrity check PASSED: Message is authentic and unaltered.")
else:
    print(" Integrity check FAILED: Message has been tampered with!")
