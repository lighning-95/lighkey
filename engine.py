import json , os
from pathlib import Path
from functools import wraps
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.hashes import SHA256
from cryptography.exceptions import InvalidTag


# Name and location of the file we store data
VAULT: Path = Path.cwd() / ".VAULT.json" 

class FileError(Exception):
    '''Raised when a vault file operation fails'''
    
class ConfigError(Exception):
    """raised when a vault configuration fails"""

class VaultFormatError(Exception):
    """raisesd when Vault data is invalid or corrupted"""

class EncodeError(Exception):
    """raised when Data could not be encoded for storage"""

class DecodeError(Exception):
    """raised data could not be decoded from stored data """


def create_private_file(path: Path, data: dict) -> None:
    """Creates a private JSON file without overwriting an existing one"""
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)



def config(master_passwd) -> None:
    """Sets up the password managers vaults configuration"""
    if os.path.exists(VAULT):
        return
    scrypt_salt: bytes = os.urandom(32)
    sub_key_salt: bytes = os.urandom(32)
    search_key_salt: bytes = os.urandom(32)
    nonce_for_master_key: bytes = os.urandom(12)
    master_key: bytes = AESGCM.generate_key(256)

    kek: bytes = Master.get_key_encrypton_key(master_passwd,scrypt_salt)

    aes_kek: AESGCM = AESGCM(kek)

    aad_for_master_key: bytes = b'lighKey/master_key/aad'
    encrypted_master_key: bytes = aes_kek.encrypt(nonce_for_master_key, master_key, aad_for_master_key)
    

    json_data: dict = {
        "scrypt_salt":scrypt_salt.hex(),
        "master_key": encrypted_master_key.hex() ,
        "master_key_nonce": nonce_for_master_key.hex(),
        "search_key_salt":search_key_salt.hex(),
        "sub_key_salt":sub_key_salt.hex(),
        "entries":{}
    }

    try:
        create_private_file(VAULT, json_data)
    except OSError as e:
        raise ConfigError from e



def global_error_handler(fx):
    """Converts common errors into custom vault errors"""
    @wraps(fx)
    def wrapper(*args, **kwargs):
        try:
            return fx(*args, **kwargs)
        except VaultFormatError:
            raise
        except InvalidTag as e:
            raise VaultFormatError from e
        except UnicodeEncodeError as e:
            raise EncodeError from e
        except UnicodeDecodeError as e:
            raise DecodeError from e

        except (KeyError, 
                TypeError, 
                ValueError, 
                json.JSONDecodeError,
                ) as e:
            raise VaultFormatError(
                "Vault data was corrupted"
            ) from e
        except (OSError) as e:
            raise FileError from e
    return wrapper



class Master:
    """handles master key and key derivations"""
    @staticmethod
    def get_key_encrypton_key(master_passwd:str, scrypt_salt: bytes) -> bytes:
        """Derives a key from the master password and scrypt_salt"""
        return Scrypt(
                scrypt_salt,
                32,
                2**19,
                8,1
            ).derive(master_passwd.encode())
    

    @staticmethod
    def get_key(key_salt: bytes, master_key: bytes, site_name: str = "Optional") -> bytes:
        """Derives a key from the master key for specific purposes or site id"""
        return HKDF(
            SHA256(),
            32,
            key_salt,
            info=site_name.title().strip().encode()
        ).derive(master_key)


    @staticmethod
    def verify_master_password_and_get_master_key(master_passwd: str) -> bytes | bool:
        """Verifies the master password and returns master key if master password was correct
        else returns False""" 
        try:
            
            data = File.load_metadata()
            scrypt_salt = File.load_scrypt_salt(data)
            kek = Master.get_key_encrypton_key(master_passwd,scrypt_salt )
            aad_for_master_key = b'lighKey/master_key/aad'
            master_key_nonce = File.load_nonce_for_master_key(data)
            encrypted_master_key = File.load_encrypted_master_key(data)
            kek_aes = AESGCM(kek)
            return kek_aes.decrypt(master_key_nonce, encrypted_master_key, aad_for_master_key)
        except InvalidTag:
            return False
       


class File:
    """handles reading and writing vault data"""


    @staticmethod
    @global_error_handler
    def load_metadata() -> dict:
        """Loads the vault's metadata"""
       
        with open(VAULT, encoding='utf-8') as f:
            data: dict = json.load(f)
        return data

    @staticmethod
    @global_error_handler
    def load_scrypt_salt(data: dict) -> bytes:
        return bytes.fromhex(data.get('scrypt_salt'))
    
    @staticmethod
    @global_error_handler
    def load_encrypted_master_key(data: dict) -> bytes:
        return bytes.fromhex(data.get("master_key"))

    @staticmethod
    @global_error_handler
    def load_nonce_for_master_key(data: dict) -> bytes:
        return bytes.fromhex(data.get("master_key_nonce"))

    
    @staticmethod
    @global_error_handler
    def load_search_key_salt(data: dict) -> bytes:
        return bytes.fromhex(data.get("search_key_salt"))

    @staticmethod
    @global_error_handler
    def load_sub_key_salt(data: dict) -> bytes:
        return bytes.fromhex(data.get("sub_key_salt"))

    @staticmethod
    @global_error_handler
    def load_entries():
        """loads all stored entries"""

        data = File.load_metadata()
        entries = data.get('entries')
        if not isinstance(entries, dict):
            raise VaultFormatError("Invalid entries data")
        return entries


    @staticmethod
    @global_error_handler
    def save_entries(entry: dict) -> None:
        """Saves entry to the vault"""

        data: dict = File.load_metadata()
        data["entries"] = entry
        with open(VAULT, 'w', encoding='utf-8') as f:
            json.dump(data, f,indent=2) 



class Entries:
    """manages stored entries"""

    @staticmethod
    @global_error_handler
    def is_site_exists(search_key: bytes ,master_key: bytes,site_name: str) -> bool:
        """checks whether a site already exists"""
        old_data = File.load_entries()
        search_id: bytes = Master.get_key(search_key ,master_key ,site_name) 
        
        return True if search_id.hex() in old_data else False
    

    @staticmethod
    @global_error_handler
    def add_new_entriy(master_key: bytes,search_key: bytes, aes: AESGCM,
     site_name: str, site_password: str, username: str) -> bool:
        """encrypts and saves a new entry"""

        old_data: dict = File.load_entries()
        search_id: bytes = Master.get_key(search_key,master_key,site_name)
        nonce: bytes = os.urandom(12)
        text: str = json.dumps(
            {
            "user_name":username,
            "site_name":site_name,
            "site_password":site_password
            }
        )
        plain_text: bytes = text.encode("utf-8")
    
        chipher: bytes = aes.encrypt(nonce, plain_text, search_id)        
        
        new_data: dict = old_data | {search_id.hex() : {
            "nonce": nonce.hex(),
            "chipher": chipher.hex() 
            }
        }
        File.save_entries(new_data)
        return True
        

    @staticmethod
    @global_error_handler
    def search_entry(master_key: bytes ,search_key: bytes,aes: AESGCM,
     site_name: str ) -> tuple:
        """Finds and decrypt a site's entry"""
        old_entries: dict = File.load_entries()
        search_id: str = Master.get_key(search_key,master_key, site_name).hex()
        
        data: dict = old_entries[search_id]

        nonce: bytes = bytes.fromhex(data.get("nonce"))
        chipher: bytes = bytes.fromhex(data.get("chipher"))
    
        decrypted_text: bytes = aes.decrypt(nonce, chipher, bytes.fromhex(search_id))
        decrypted_text: str = json.loads(decrypted_text.decode("utf-8"))
        entry: tuple = (
                decrypted_text.get("site_name"),
                decrypted_text.get("user_name"),
                decrypted_text.get("site_password")
        )

        if None in entry:
            raise VaultFormatError("Invalid entry format") 
        if not all(isinstance(value, str) for value in entry):
            raise VaultFormatError("Invalid vault format")
    
        return entry

    @staticmethod
    @global_error_handler
    def search_all_entries(aes: AESGCM) -> list[[]]:
        """Decrypts and returns all stored entries"""
        old_entries: dict = File.load_entries()
        entries: list = []

        for search_id, entry in old_entries.items(): 
             
            nonce: bytes = bytes.fromhex(entry.get("nonce"))
            chipher: bytes = bytes.fromhex(entry.get("chipher"))
    
            decrypted_text: bytes = aes.decrypt(nonce, chipher, bytes.fromhex(search_id))
            decrypted_text: dict = json.loads(decrypted_text.decode("utf-8"))
            entry: list = [
                    decrypted_text.get("site_name"),
                    decrypted_text.get("user_name"),
                    decrypted_text.get("site_password")
            ]

            if None in entry:
                raise VaultFormatError("Vault data was corrupted")
            if not all(isinstance(value, str) for value in entry):
                raise VaultFormatError("Invalid vault data")

            entries.append(entry)

        return entries

    @staticmethod
    @global_error_handler
    def remove_entry(master_key: bytes,search_key: bytes, site_name: str):
        """Removes a site's entry from the vault"""
        
        old_entries: dict = File.load_entries()
        search_id: str = Master.get_key(search_key,master_key,site_name).hex()
        old_entries.pop(search_id)
        File.save_entries(old_entries)
