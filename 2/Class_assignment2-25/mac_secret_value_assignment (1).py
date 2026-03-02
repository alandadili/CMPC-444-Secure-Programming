import hashlib

# Define shared secret value S
S = b"my_shared_secret_value"
print(f"Shared Secret S: {S.decode()}\n")

# Define message (in bytes)
message = b"Hello, this is an authenticated message!"
print(f"Message: {message.decode()}\n")

# At sender-side, concatenate Message + S and compute Hash(Message || S)
combined_sender = message + S
mac = hashlib.sha256(combined_sender).hexdigest()
print(f"Computed MAC Hash(Message || S): {mac}\n")

# Sender sends Message + Hash(Message || S)
transmitted_message = message
transmitted_mac = mac

# Receive Message + Hash(Message || S) at Destination
# Recompute Hash using S
combined_receiver = transmitted_message + S
recomputed_mac = hashlib.sha256(combined_receiver).hexdigest()
print(f"Receiver's Recomputed MAC:       {recomputed_mac}\n")

# Verify the integrity of message
if recomputed_mac == transmitted_mac:
    print(" Integrity check PASSED: Message is authentic and unaltered.\n")
else:
    print(" Integrity check FAILED: Message has been tampered with!\n")

# ---- Repeat with modified message ----
print("=" * 55)
print("Repeating with a MODIFIED message after computing MAC...")
print("=" * 55 + "\n")

# Compute MAC at sender's side on original message
combined_sender2 = message + S
mac2 = hashlib.sha256(combined_sender2).hexdigest()
print(f"Original MAC Hash(Message || S): {mac2}\n")

# Modify message AFTER computing MAC
modified_message = b"Hello, this is a TAMPERED message!"
print(f"Modified Message: {modified_message.decode()}\n")

# Recompute MAC using the modified message at receiver
combined_receiver2 = modified_message + S
recomputed_mac2 = hashlib.sha256(combined_receiver2).hexdigest()
print(f"Receiver's Recomputed MAC:       {recomputed_mac2}")
print(f"Transmitted MAC:                 {mac2}\n")

# Verify integrity
if recomputed_mac2 == mac2:
    print(" Integrity check PASSED: Message is authentic and unaltered.")
else:
    print(" Integrity check FAILED: Message has been tampered with!")
