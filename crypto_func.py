from cryptography.fernet import Fernet, InvalidToken
import base64, os
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
from typing import Optional


def normalize_key(user_input: str, salt: Optional[bytes] = None):

    # Case 1: already a Fernet key (44 chars, base64 string)
    if len(user_input) == 44:
        return user_input.encode(), salt    

    # Case 2: treat it as a password -> derive Fernet key
    if salt is None:
        salt = os.urandom(16)  # random salt for first-time use

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,  
        iterations=390000,
        backend=default_backend()
    )
    derived_key = base64.urlsafe_b64encode(kdf.derive(user_input.encode()))
    return derived_key, salt




def encrypt_message(user_input, message, salt=None):
    key, salt = normalize_key(user_input, salt)
    f = Fernet(key)
    encrypted = f.encrypt(message.encode())
    return encrypted, salt


def decrypt_message(user_input, encrypted, salt):
    key, _ = normalize_key(user_input,salt)  # must use same salt to re-derive
    f = Fernet(key)
    try:   
       decrypted = f.decrypt(encrypted)
       return decrypted.decode()
    except InvalidToken:
        return "holy rofla get the real password"

