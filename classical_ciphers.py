"""
Task 2 - Classical Cryptography Implementation
INSA Summer Talent 2026
Participant: Surafel Asfawosen Haile (ID: CTC-5229-26)
"""

def caesar_encrypt(plaintext: str, shift: int) -> str:
    result = []
    for char in plaintext:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifted))
        else:
            result.append(char)
    return "".join(result)

def caesar_decrypt(ciphertext: str, shift: int) -> str:
    return caesar_encrypt(ciphertext, -shift)

def vigenere_encrypt(plaintext: str, key: str) -> str:
    result = []
    key = key.upper()
    key_length = len(key)
    key_index = 0
    
    for char in plaintext:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shift = ord(key[key_index % key_length]) - ord('A')
            shifted = (ord(char) - base + shift) % 26 + base
            result.append(chr(shifted))
            key_index += 1
        else:
            result.append(char)
    return "".join(result)

def vigenere_decrypt(ciphertext: str, key: str) -> str:
    result = []
    key = key.upper()
    key_length = len(key)
    key_index = 0
    
    for char in ciphertext:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shift = ord(key[key_index % key_length]) - ord('A')
            shifted = (ord(char) - base - shift) % 26 + base
            result.append(chr(shifted))
            key_index += 1
        else:
            result.append(char)
    return "".join(result)

def main():
    print("=" * 60)
    print(" TASK 2: CLASSICAL CRYPTOGRAPHY DEMONSTRATION")
    print(" Participant: Surafel Asfawosen Haile (ID: CTC-5229-26)")
    print("=" * 60)
    
    plaintext = "INSA SUMMER TALENT"
    print(f"\nTarget Plaintext: {plaintext}")
    
    # 1. Caesar Cipher Demo
    shift = 3
    print("\n--- 1. CAESAR CIPHER ---")
    print(f"Shift / Key: {shift}")
    caesar_enc = caesar_encrypt(plaintext, shift)
    caesar_dec = caesar_decrypt(caesar_enc, shift)
    print(f"Encrypted Ciphertext: {caesar_enc}")
    print(f"Decrypted Plaintext:  {caesar_dec}")
    
    # 2. Vigenère Cipher Demo
    vigenere_key = "KEY"
    print("\n--- 2. VIGENÈRE CIPHER ---")
    print(f"Keyword / Key: {vigenere_key}")
    vig_enc = vigenere_encrypt(plaintext, vigenere_key)
    vig_dec = vigenere_decrypt(vig_enc, vigenere_key)
    print(f"Encrypted Ciphertext: {vig_enc}")
    print(f"Decrypted Plaintext:  {vig_dec}")
    print("=" * 60)

if __name__ == "__main__":
    main()
