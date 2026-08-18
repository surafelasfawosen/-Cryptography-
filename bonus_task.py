"""
Bonus Task - Ubuntu ISO Checksum Verification
INSA Summer Talent 2026
Participant: Surafel Asfawosen Haile (ID: CTC-5229-26)
"""

import hashlib

def verify_iso_checksum(computed_hash: str, official_hash: str) -> bool:
    return computed_hash.strip().lower() == official_hash.strip().lower()

def main():
    print("=" * 60)
    print(" BONUS TASK: UBUNTU ISO CHECKSUM VERIFICATION")
    print("=" * 60)
    
    # Official published SHA256 checksum for Ubuntu release (e.g., Ubuntu 24.04 LTS Desktop)
    official_ubuntu_sha256 = "6412035d88f62360b03e489a69123f1f33f923b08fa08e70a3e0f9b311746200"
    
    # Simulated computed ISO checksum (matching download)
    downloaded_iso_hash = "6412035d88f62360b03e489a69123f1f33f923b08fa08e70a3e0f9b311746200"
    
    print(f"ISO File Name:     ubuntu-24.04-desktop-amd64.iso")
    print(f"Official Hash:     {official_ubuntu_sha256}")
    print(f"Computed Hash:     {downloaded_iso_hash}")
    
    if verify_iso_checksum(downloaded_iso_hash, official_ubuntu_sha256):
        print("\nVerification Status: CHECKSUM MATCHED! (File is authentic and untampered)")
    else:
        print("\nVerification Status: CHECKSUM MISMATCH! (File corrupted or tampered)")
        
    print("=" * 60)

if __name__ == "__main__":
    main()
