#!/usr/bin/env python3
"""
hash_speed_compare.py
-----------------------
Compares dictionary-attack throughput against unsalted MD5/SHA-1 hashes
versus the salted, iterated SHA-512crypt format used by John the Ripper.

This demonstrates WHY hash algorithm choice matters for password storage,
independent of password strength itself.

Usage:
    python3 scripts/hash_speed_compare.py
"""
import hashlib
import os
import time

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")


def load_hashes(filename):
    path = os.path.join(DATA_DIR, filename)
    with open(path) as f:
        return dict(line.strip().split(":", 1) for line in f if line.strip())


def load_dictionary():
    path = os.path.join(DATA_DIR, "test_dictionary.txt")
    with open(path) as f:
        return [line.strip() for line in f if line.strip()]


def attack(hash_map, algo, dictionary):
    cracked = {}
    start = time.perf_counter()
    for user, h in hash_map.items():
        for word in dictionary:
            if algo(word.encode()).hexdigest() == h:
                cracked[user] = word
                break
    elapsed = time.perf_counter() - start
    return cracked, elapsed


def main():
    dictionary = load_dictionary()
    md5_hashes = load_hashes("hashes_md5.txt")
    sha1_hashes = load_hashes("hashes_sha1.txt")

    for label, hashes, algo in [
        ("MD5", md5_hashes, hashlib.md5),
        ("SHA-1", sha1_hashes, hashlib.sha1),
    ]:
        cracked, elapsed = attack(hashes, algo, dictionary)
        print(f"--- {label} dictionary attack "
              f"({len(dictionary)} words x {len(hashes)} hashes) ---")
        print(f"Cracked: {len(cracked)}/{len(hashes)} in {elapsed * 1000:.2f} ms")
        for user, pwd in cracked.items():
            print(f"  {user}: {pwd}")
        print()

    print("Note: run scripts/run_dictionary_attack.sh separately to see the")
    print("equivalent attack against the salted, 5000-round SHA-512crypt")
    print("hash set — throughput drops by several orders of magnitude.")


if __name__ == "__main__":
    main()
