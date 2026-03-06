import os
from cryptography.fernet import Fernet
from django.conf import settings

def get_encryption_key():
    # Use a fixed key from settings or generate one
    key = getattr(settings, 'FILE_ENCRYPTION_KEY', None)
    if not key:
        # In a real app, this should be stored securely and not regenerated
        key = Fernet.generate_key()
        # Log this or save to a file for persistence if not provided in settings
    return key

def encrypt_file(file_content: bytes) -> bytes:
    key = settings.FILE_ENCRYPTION_KEY
    if isinstance(key, str):
        key = key.encode()
    f = Fernet(key)
    return f.encrypt(file_content)

def decrypt_file(encrypted_content: bytes) -> bytes:
    key = settings.FILE_ENCRYPTION_KEY
    if isinstance(key, str):
        key = key.encode()
    f = Fernet(key)
    return f.decrypt(encrypted_content)
