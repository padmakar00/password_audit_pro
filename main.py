# main.py

from cli import parse_args
from core.dictionary import load_wordlist
from core.cracker import dictionary_attack, brute_force_attack
from core.report import save_report

def load_hashes(path):
    data = {}
    with open(path) as f:
        for line in f:
            user, hash_val = line.strip().split(":")
            data[user] = hash_val
    return data

def main():
    args = parse_args()
    hashes = load_hashes(args.hashfile)

    results = {}

    if args.mode == "dictionary":
        wordlist = load_wordlist(args.wordlist)
        for user, h in hashes.items():
            results[user] = dictionary_attack(h, wordlist)

    elif args.mode == "bruteforce":
        for user, h in hashes.items():
            results[user] = brute_force_attack(h)

    save_report(results)
    print("✅ Done! Check output/report.txt")

if __name__ == "__main__":
    main()