# core/analyzer.py

import math
import re

def entropy(password):
    charset = 0
    if re.search(r"[a-z]", password): charset += 26
    if re.search(r"[A-Z]", password): charset += 26
    if re.search(r"[0-9]", password): charset += 10
    if re.search(r"[!@#$%^&*]", password): charset += 10

    return round(len(password) * math.log2(charset), 2)

def strength(password):
    e = entropy(password)
    if e < 30:
        return "Weak"
    elif e < 60:
        return "Medium"
    return "Strong"