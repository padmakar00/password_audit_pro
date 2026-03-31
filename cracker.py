# core/cracker.py

import time
from core.hash_engine import hash_password, detect_hash_type

def dictionary_attack(hash_value, wordlist):
    hash_type = detect_hash_type(hash_value)

    attempts = 0
    start = time.time()

    for word in wordlist:
        attempts += 1
        if hash_password(word, hash_type) == hash_value:
            return {
                "password": word,
                "attempts": attempts,
                "time": round(time.time() - start, 2),
                "hash_type": hash_type
            }

    return None