
# 🔐 lighKey

A local, terminal-based password manager built with Python.
lighKey is a personal project designed to store and manage account credentials locally. It uses a master password, cryptographic key derivation, and AES-GCM encryption to protect stored credentials.


### ✨ Features
🔑 Master-password authentication

🔒 AES-GCM encryption for stored credentials

🛡️ Scrypt-based master-key derivation

🔐 HKDF-based derivation of purpose-specific keys

🔑 Built-in password generator with URI safe mode and full ASCII mode

➕ Add and update saved credentials

🔎 Search for saved accounts

📋 View stored entries

🗑️ Delete saved entries

🖥️ Interactive terminal interface using Rich and Questionary

📁 Local JSON vault storage

##### 🧰 Built With
- Python
- cryptography
- Rich
- Questionary


### 📦 Installation

Make sure __Python 3__ and __pip__ are installed on your system.

#### 🪟 Windows

Open PowerShell or Command Prompt, then paste it.

```
git clone https://github.com/lighning-95/lighkey.git
cd lighkey
py -m pip install -r requirements.txt
py app.py
```
If "__py__" is unavailable, try '__python__" instead.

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


__Note:__ lighKey's Scrypt configuration may require around __1 GiB__ of memory for a derivation, plus additional overhead. Ensure your device has sufficient available memory.

#### 🚀 Usage

__After installation and launching lighkey__.

- Create your vault and master password on first use.
- Enter your master password to unlock an existing vault.
- Use the interactive terminal menu to manage your saved credentials.

#### 📂 Storage

lighKey stores its local vault in:

.Vault.json in project directory

Keep this file private and maintain a secure backup. Never upload your vault or real credentials to internet.


### 🔑 Password generator

- Cryptographically Secure Generation - Uses Python's secrets module to generate cryptographically strong, unpredictable passwords.

- URI-Safe Mode – Uses URL-safe special characters (-, _, ., ~) to ensure compatibility with URLs.
  
- Full ASCII Mode – Supports uppercase letters, lowercase letters, digits, and all ASCII punctuation characters.
  
- Character Diversity – Guarantees at least one uppercase letter, one lowercase letter, one digit, and one special character in every generated password.
  
- Customizable Length – Supports password lengths ranging from 4 to 256 characters.


### 🔐 Security Notice

lighKey uses established cryptographic libraries, but it has not been independently audited and should not yet be considered a verified secure password manager.
Use a strong, unique master password.
Keep your device, vault, and backups secure.
Do not upload vault data, passwords, or secret key material to the internet.
The device secret is stored alongside the vault, so it does not provide independent protection if both are obtained by an attacker.

Encryption cannot protect credentials while they are exposed in application memory or on a compromised device.

Review error handling, file permissions, vault integrity, backups, and key management before relying on this project for important accounts.

This project is intended for learning and personal development. Use at your own risk.

### 🛠️ Requirements

Dependencies are listed in requirements.txt.

#### 👤 Author
[__lighning-95__](https://www.github.com/lighning-95)



#### 📄 License

This project is licensed under the MIT License. See the LICENSE file for details.

___lighkey___ - _Your computer, Your vault, Your privacy_

