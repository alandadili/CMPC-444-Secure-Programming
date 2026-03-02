def encrypt_rc4(message, key):
    S = list(range(256))
    j = 0
    key_length = len(key)

    for i in range(256):
        j = (j + S[i] + key[i % key_length]) % 256
        S[i], S[j] = S[j], S[i]

    i = 0
    j = 0
    out = bytearray()

    for m in message:
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]  

        K = S[(S[i] + S[j]) % 256]
        out.append(m ^ K)
    return bytes(out)


if __name__ == "__main__":
    key = b"MyKey"
    pt = b"Secure Programming"

    ct = encrypt_rc4(pt, key)
    print(f"Cipher (Hex): {ct.hex()}")
    decrypted = encrypt_rc4(ct, key)
    print("Decrypted:", decrypted.decode())
