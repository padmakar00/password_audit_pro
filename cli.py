# cli.py
import argparse

def parse_args():
    parser = argparse.ArgumentParser(description="Password Audit Tool")

    parser.add_argument("--mode", choices=["dictionary", "bruteforce"], required=True)
    parser.add_argument("--hashfile", required=True)
    parser.add_argument("--wordlist", default="data/wordlist.txt")

    return parser.parse_args()