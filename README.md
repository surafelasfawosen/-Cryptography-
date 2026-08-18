# Cryptography Practical Assessment - CMD Terminal Guide

**Participant Name:** Surafel Asfawosen Haile  
**Participant ID:** CTC-5229-26  
**Course:** Cryptography Practical Assessment (INSA Summer Talent 2026)  
**Environment:** Windows Command Prompt (CMD)  

---

## 📍 Step 0: Open CMD & Navigate to Workspace
Open your Command Prompt (CMD) and run:

```cmd
cd C:\Users\SURA\Desktop\crypto
```

---

## 🔹 TASK 1: File Operations & Hashing (CMD)

### Step 1: Create `message.txt` with participant details
```cmd
(
echo INSA Summer Talent 2026
echo Cryptography Practical Assessment
echo Participant: Surafel Asfawosen Haile
echo Date: 05 August 2026
echo Operating System: Windows 11
) > message.txt
```

### Step 2: Display contents of `message.txt`
```cmd
type message.txt
```

### Step 3: Compute MD5, SHA-1, and SHA-256 hashes (using Windows built-in `certutil`)
```cmd
certutil -hashfile message.txt MD5
certutil -hashfile message.txt SHA1
certutil -hashfile message.txt SHA256
```

### Step 4: Save each hash digest to separate files (`md5.txt`, `sha1.txt`, `sha256.txt`)
```cmd
powershell -Command "(Get-FileHash message.txt -Algorithm MD5).Hash | Set-Content md5.txt"
powershell -Command "(Get-FileHash message.txt -Algorithm SHA1).Hash | Set-Content sha1.txt"
powershell -Command "(Get-FileHash message.txt -Algorithm SHA256).Hash | Set-Content sha256.txt"
```

### Step 5: Verify saved hash files
```cmd
type md5.txt
type sha1.txt
type sha256.txt
```

### Step 6: Modify 1 character in `message.txt` (changing `Surafel` to `Surafek`)
```cmd
(
echo INSA Summer Talent 2026
echo Cryptography Practical Assessment
echo Participant: Surafek Asfawosen Haile
echo Date: 05 August 2026
echo Operating System: Windows 11
) > message.txt
```

### Step 7: Compute SHA-256 hash again to observe the Avalanche Effect
```cmd
certutil -hashfile message.txt SHA256
```
*(Notice how changing just one letter 'l' to 'k' produces a completely different hash digest!)*

---

## 🔹 TASK 2: Classical Cryptography (Caesar & Vigenère Ciphers)

Run the Python script in CMD to test encryption and decryption of `INSA SUMMER TALENT`:

```cmd
python classical_ciphers.py
```

---

## 🔹 TASK 3: Hashing & Password Authentication

### Part A (File Integrity on `crypto.docx`) & Part B (Password Authentication for `Summer@2026`):
Run the Python script in CMD:

```cmd
python task3_demo.py
```

---

## 🔹 BONUS TASK: ISO Checksum Verification

Run the Python script in CMD:

```cmd
python bonus_task.py
```

Or calculate SHA-256 of any file directly in CMD using `certutil`:

```cmd
certutil -hashfile crypto.docx SHA256
```
