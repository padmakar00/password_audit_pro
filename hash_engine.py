# core/hash_engine.py

import hashlib

def detect_hash_type(hash_value):
    if len(hash_value) == 32:
        return "md5"
    elif len(hash_value) == 64:
        return "sha256"
    elif len(hash_value) == 128:
        return "sha512"
    else:
        return "unknown"

def hash_password(password, hash_type):
    if hash_type == "md5":
        return hashlib.md5(password.encode()).hexdigest()
    elif hash_type == "sha512":
        return hashlib.sha512(password.encode()).hexdigest()
    else:
        return hashlib.sha256(password.encode()).hexdigest()