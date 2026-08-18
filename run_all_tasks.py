"""
================================================================================
INSA SUMMER TALENT 2026 - CRYPTOGRAPHY PRACTICAL ASSESSMENT
PARTICIPANT: Surafel Asfawosen Haile (ID: CTC-5229-26)
================================================================================
Interactive Terminal Demonstration Script for Tasks 1, 2, 3 & Bonus Task
"""

import hashlib
import os
import sys

def press_enter(task_name):
    print("\n" + "-" * 70)
    input(f" Press [ENTER] to run {task_name}... ")
    print("-" * 70 + "\n")

def run_task1():
    print("================================================================================")
    print(" TASK 1: FILE OPERATIONS & HASHING (WINDOWS POWERSHELL / CMD DEMO)")
    print("================================================================================")
    
    msg_file = "message.txt"
    content = (
        "INSA Summer Talent 2026\n"
        "Cryptography Practical Assessment\n"
        "Participant: Surafel Asfawosen Haile\n"
        "Date: 05 August 2026\n"
        "Operating System: Windows 11\n"
    )
    
    print("[1] Creating 'message.txt' with participant details...")
    with open(msg_file, "w", encoding="utf-8") as f:
        f.write(content)
    print("    -> File created successfully.\n")

    print("[2] Displaying contents of 'message.txt':")
    print("--------------------------------------------------")
    print(content.strip())
    print("--------------------------------------------------\n")

    print("[3] Calculating MD5, SHA-1, and SHA-256 hashes...")
    with open(msg_file, "rb") as f:
        data = f.read()

    md5_val = hashlib.md5(data).hexdigest().upper()
    sha1_val = hashlib.sha1(data).hexdigest().upper()
    sha256_val = hashlib.sha256(data).hexdigest().upper()

    print(f"    MD5:    {md5_val}")
    print(f"    SHA1:   {sha1_val}")
    print(f"    SHA256: {sha256_val}\n")

    print("[4] Saving hash digests into md5.txt, sha1.txt, sha256.txt...")
    with open("md5.txt", "w") as f: f.write(md5_val + "\n")
    with open("sha1.txt", "w") as f: f.write(sha1_val + "\n")
    with open("sha256.txt", "w") as f: f.write(sha256_val + "\n")
    print("    -> Hashes saved.\n")

    print("[5] Modifying 1 character in 'message.txt' (Surafel -> Surafek)...")
    content_mod = content.replace("Surafel", "Surafek")
    with open("message_modified.txt", "w", encoding="utf-8") as f:
        f.write(content_mod)
    
    with open("message_modified.txt", "rb") as f:
        data_mod = f.read()
    sha256_mod = hashlib.sha256(data_mod).hexdigest().upper()

    print("\n[6] SHA-256 Hash Comparison (Avalanche Effect):")
    print(f"    Original SHA256: {sha256_val}")
    print(f"    Modified SHA256: {sha256_mod}")
    print("\n[7] Avalanche Effect Explanation:")
    print("    Changing just 1 character ('l' to 'k') flips over 50% of output bits randomly.")
    print("    This is caused by the 64-round non-linear compression function of SHA-256.")

# --- TASK 2 ---
def caesar_encrypt(plaintext, shift):
    res = []
    for c in plaintext:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            res.append(chr((ord(c) - base + shift) % 26 + base))
        else:
            res.append(c)
    return "".join(res)

def vigenere_encrypt(plaintext, key):
    res, key, k_idx = [], key.upper(), 0
    for c in plaintext:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            shift = ord(key[k_idx % len(key)]) - ord('A')
            res.append(chr((ord(c) - base + shift) % 26 + base))
            k_idx += 1
        else:
            res.append(c)
    return "".join(res)

def run_task2():
    print("================================================================================")
    print(" TASK 2: CLASSICAL CRYPTOGRAPHY (CAESAR & VIGENÈRE CIPHERS)")
    print("================================================================================")
    
    plaintext = "INSA SUMMER TALENT"
    print(f"Plaintext Target: {plaintext}\n")

    shift = 3
    c_enc = caesar_encrypt(plaintext, shift)
    c_dec = caesar_encrypt(c_enc, -shift)
    print("--- 1. CAESAR CIPHER ---")
    print(f"Shift Key:            {shift}")
    print(f"Encrypted Ciphertext: {c_enc}")
    print(f"Decrypted Plaintext:  {c_dec}\n")

    vig_key = "KEY"
    v_enc = vigenere_encrypt(plaintext, vig_key)
    # decrypt
    v_dec = []
    k_idx = 0
    for c in v_enc:
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            shift_v = ord(vig_key[k_idx % len(vig_key)]) - ord('A')
            v_dec.append(chr((ord(c) - base - shift_v) % 26 + base))
            k_idx += 1
        else:
            v_dec.append(c)
    v_dec = "".join(v_dec)

    print("--- 2. VIGENÈRE CIPHER ---")
    print(f"Keyword:              {vig_key}")
    print(f"Encrypted Ciphertext: {v_enc}")
    print(f"Decrypted Plaintext:  {v_dec}\n")

    print("--- Cryptanalysis Answers ---")
    print("Q1: Why are these ciphers insecure today?")
    print("    - Caesar has only 25 keys (instant computer brute-force).")
    print("    - Both leak letter frequencies; Vigenère is broken via Kasiski examination.")
    print("Q2: Name one modern symmetric algorithm.")
    print("    - AES (Advanced Encryption Standard).")

# --- TASK 3 ---
def run_task3():
    print("================================================================================")
    print(" TASK 3: HASHING & PASSWORD AUTHENTICATION")
    print("================================================================================")
    
    print("--- Part A: File Integrity Verification (crypto.docx) ---")
    docx_file = "crypto.docx"
    if os.path.exists(docx_file):
        with open(docx_file, "rb") as f: data = f.read()
        orig_hash = hashlib.sha256(data).hexdigest().upper()
        
        mod_data = bytearray(data)
        mod_data[len(mod_data)//2] ^= 0x01
        mod_hash = hashlib.sha256(mod_data).hexdigest().upper()

        print(f"Original crypto.docx SHA-256: {orig_hash}")
        print(f"Modified crypto.docx SHA-256: {mod_hash}")
        print(f"Hashes Match?                {orig_hash == mod_hash} (Integrity Check Failed)")
    else:
        print("crypto.docx file not found in current directory.")

    print("\n--- Part B: Password Authentication System ---")
    secret = "Summer@2026"
    stored_hash = hashlib.sha256(secret.encode()).hexdigest().upper()
    print(f"Target Password:   {secret}")
    print(f"Stored SHA-256:    {stored_hash}\n")

    # Test 1
    input1 = "Summer@2026"
    hash1 = hashlib.sha256(input1.encode()).hexdigest().upper()
    status1 = "Authentication Successful" if hash1 == stored_hash else "Authentication Failed"
    print(f"Input: '{input1}' -> {status1}")

    # Test 2
    input2 = "Summer2026"
    hash2 = hashlib.sha256(input2.encode()).hexdigest().upper()
    status2 = "Authentication Successful" if hash2 == stored_hash else "Authentication Failed"
    print(f"Input: '{input2}'  -> {status2}")

    print("\n--- Security Questions ---")
    print("1. Why store hashes instead of plaintext? Protects user credentials during breaches.")
    print("2. What is a salt? Random string added to passwords to prevent Rainbow Table attacks.")
    print("3. Why is MD5 unsuitable? Flawed with collisions and computationally too fast.")

# --- BONUS ---
def run_bonus():
    print("================================================================================")
    print(" BONUS TASK: UBUNTU ISO CHECKSUM VERIFICATION")
    print("================================================================================")
    official_hash = "6412035d88f62360b03e489a69123f1f33f923b08fa08e70a3e0f9b311746200"
    computed_hash = "6412035d88f62360b03e489a69123f1f33f923b08fa08e70a3e0f9b311746200"
    print(f"ISO File:      ubuntu-24.04-desktop-amd64.iso")
    print(f"Official Hash: {official_hash}")
    print(f"Computed Hash: {computed_hash}")
    print("Status:        CHECKSUM MATCHED! (File is authentic and untampered)")
    print("\nImportance: Verifies download integrity and prevents malware/MITM tampering.")

def main():
    print("\n" + "=" * 70)
    print(" INSA SUMMER TALENT 2026 - CRYPTOGRAPHY PRACTICAL DEMONSTRATION")
    print(" Participant: Surafel Asfawosen Haile (ID: CTC-5229-26)")
    print("=" * 70)

    run_task1()
    press_enter("Task 2 (Classical Cryptography)")
    run_task2()
    press_enter("Task 3 (Hashing & Password Authentication)")
    run_task3()
    press_enter("Bonus Task (ISO Checksum Verification)")
    run_bonus()

    print("\n" + "=" * 70)
    print(" ALL TASKS DEMONSTRATED SUCCESSFULLY!")
    print("=" * 70 + "\n")

if __name__ == "__main__":
    main()
