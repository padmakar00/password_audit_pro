# core/dictionary.py

from core.mutations import apply_mutations

def load_wordlist(path):
    with open(path) as f:
        words = [line.strip() for line in f]

    final_words = []
    for word in words:
        final_words.extend(apply_mutations(word))

    return list(set(final_words))