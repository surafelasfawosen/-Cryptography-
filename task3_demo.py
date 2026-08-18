"""
Task 3 - Hashing & Password Authentication
INSA Summer Talent 2026
Participant: Surafel Asfawosen Haile (ID: CTC-5229-26)
"""

import hashlib
import os

def task3_part_a():
    print("=" * 60)
    print(" TASK 3 PART A: FILE INTEGRITY VERIFICATION")
    print("=" * 60)
    
    file_path = "crypto.docx"
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found.")
        return
        
    with open(file_path, "rb") as f:
        original_data = f.read()
        
    original_hash = hashlib.sha256(original_data).hexdigest()
    print(f"File: {file_path}")
    print(f"File Size: {len(original_data)} bytes")
    print(f"Original SHA-256 Hash:  {original_hash.upper()}")
    
    # Modify 1 byte in data copy
    modified_data = bytearray(original_data)
    # Flip one bit in the middle of the binary document stream
    modified_data[len(modified_data) // 2] ^= 0x01
    
    modified_hash = hashlib.sha256(modified_data).hexdigest()
    print(f"Modified SHA-256 Hash:  {modified_hash.upper()}")
    print(f"Hashes Match? {original_hash == modified_hash}")
    print("=" * 60)

def verify_password(input_password: str, stored_hash: str) -> bool:
    input_hash = hashlib.sha256(input_password.encode('utf-8')).hexdigest()
    return input_hash.lower() == stored_hash.lower()

def task3_part_b():
    print("\n" + "=" * 60)
    print(" TASK 3 PART B: PASSWORD AUTHENTICATION DEMONSTRATION")
    print("=" * 60)
    
    target_pass = "Summer@2026"
    stored_hash = hashlib.sha256(target_pass.encode('utf-8')).hexdigest()
    
    print(f"Target Secret Password: {target_pass}")
    print(f"Stored SHA-256 Digest: {stored_hash.upper()}")
    
    # Test Attempt 1: Correct Password
    test_1 = "Summer@2026"
    print(f"\n[Test 1] User Inputs: '{test_1}'")
    if verify_password(test_1, stored_hash):
        print("Result: Authentication Successful")
    else:
        print("Result: Authentication Failed")
        
    # Test Attempt 2: Incorrect Password
    test_2 = "Summer2026"
    print(f"\n[Test 2] User Inputs: '{test_2}'")
    if verify_password(test_2, stored_hash):
        print("Result: Authentication Successful")
    else:
        print("Result: Authentication Failed")
    print("=" * 60)

if __name__ == "__main__":
    task3_part_a()
    task3_part_b()
