
# 🔐 lighKey

A local, terminal-based password manager built with Python.
lighKey is a personal project designed to store and manage account credentials locally. It uses a master password, cryptographic key derivation, and AES-GCM encryption to protect stored credentials.


### ✨ Features
🔑 Master-password authentication

🔒 AES-GCM encryption for stored credentials

🛡️ Scrypt-based master-key derivation

🔐 HKDF-based derivation of purpose-specific keys

🔑 Built-in password generator with URI safe mode and full ASCII mode

📁 Local JSON vault storage with atomic writes

➕ Add and update saved credentials

🔎 Search for saved accounts

📋 View stored entries

🗑️ Delete saved entries

🖥️ Interactive terminal interface using Rich and Questionary



##### 🧰 Built With
- Python
- cryptography
- Rich
- Questionary


### 📦 Installation

Make sure __Python 3__ and __pip__ are installed on your system.


#### 🐧 Linux  | 🍎 macOS 

Open your Terminal, then paste it.

```
git clone https://github.com/lighning-95/lighkey.git
cd lighkey
python3 -m pip install -r requirements.txt
python3 app.py
```


If you are in linux and your distribution restricts system-wide pip installations, create a virtual environment:

```
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 app.py
```

#### 📱 android (Termux)

Open termux, then paste it.

```
pkg update -y && pkg upgrade -y
pkg install python git python-cryptography -y
git clone https://github.com/lighning-95/lighkey.git
cd lighkey
python3 -m pip install -r requirements.txt
python3 app.py
```


__Note:__ lighKey's Scrypt configuration may require around __512 MiB__ of memory for a derivation, plus additional overhead. Ensure your device has sufficient available memory.

#### 🚀 Usage

__After installation and launching lighkey__.

- Create your vault and master password on first use.
- Enter your master password to unlock an existing vault.
- Use the interactive terminal menu to manage your saved credentials.

#### 📂 Storage

__lighKey stores its local vault in:__

.Vault.json in project directory

- Keep this file private and maintain a secure backup.
- Never upload your vault or real credentials to internet.
- __Atomic Writes:__ lighKey uses atomic write operations when updating the vault to help prevent data corruption or partial writes if an operation is interrupted.

### 🔑 Password generator

- Cryptographically Secure Generation - Uses Python's secrets module to generate cryptographically strong, unpredictable passwords.

- URI-Safe Mode – Uses URL-safe special characters (-, _, ., ~) to ensure compatibility with URLs.
  
- Full ASCII Mode – Supports uppercase letters, lowercase letters, digits, and all ASCII punctuation characters.
  
- Character Diversity – Guarantees at least one uppercase letter, one lowercase letter, one digit, and one special character in every generated password.
  
- Customizable Length – Supports password lengths ranging from 4 to 256 characters.


 ## 🔐 Security Notice

lighKey uses established cryptographic libraries (__Scrypt__, __HKDF__, and __AES-GCM__) alongside __atomic file writes__ (__0o600__ permissions) to protect your vault against both offline attacks and mid-save corruption. However, as a personal open-source project, it has not undergone a formal third-party security audit—please review the code and keep a few best practices in mind:
- __Protect Your Master Password:__ Choose a strong, unique master password—there is no way to recover your vault if it is forgotten.
- __Keep Your Vault & Backups Private:__ Never upload _.VAULT.json_, _passwords_, or _secret key material_ to public repositories or unencrypted cloud storage. Keep regular backups of your vault file in a safe place.
 • __Device & Malware Security:__ Encryption protects your vault while it is locked on disk, not while credentials are unlocked in active memory or if your device is compromised with malware (such as keyloggers or spyware that can capture your master password as you type it).
 • __Personal Use Disclaimer:__ This project is built for personal use, transparency, and learning. Verify your backups and setup before relying on it for critical accounts.

### 🛠️ Requirements

Dependencies are listed in requirements.txt.

#### 👤 Author
[__lighning-95__](https://www.github.com/lighning-95)



#### 📄 License

This project is licensed under the MIT License. See the LICENSE file for details.

___lighkey___ - _Your computer, Your vault, Your privacy_

