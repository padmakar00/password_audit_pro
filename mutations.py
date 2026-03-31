# core/mutations.py

def apply_mutations(word):
    mutations = []

    mutations.append(word)
    mutations.append(word.upper())
    mutations.append(word.capitalize())
    mutations.append(word + "123")
    mutations.append(word + "@123")

    # Leetspeak
    leet = word.replace("a", "@").replace("o", "0").replace("e", "3")
    mutations.append(leet)

    return list(set(mutations))