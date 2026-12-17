#!/usr/bin/env python3
"""
generate_hashes.py
-------------------
Generates a synthetic set of username:password pairs and hashes them in
three formats (SHA-512crypt, MD5, SHA-1) for use in an isolated password
auditing lab exercise.

IMPORTANT: All usernames/passwords here are synthetic sample data created
for this lab only. Do NOT point this script at real credentials or
production systems.

Usage:
    python3 generate_hashes.py

Outputs (written to ../data/):
    hashes_sha512crypt.txt   - salted, 5000-round SHA-512crypt (modern /etc/shadow style)
    hashes_md5.txt           - unsalted MD5 (legacy / weak application practice)
    hashes_sha1.txt          - unsalted SHA-1 (legacy / weak application practice)
"""
import crypt
import hashlib
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

USERS = ["jdoe", "asmith", "rpatel", "mkhan", "tverma",
         "guser1", "guser2", "nreddy", "svarma", "kgupta"]

# Synthetic sample passwords: mix of weak, moderate, and strong examples
SAMPLE_PASSWORDS = [
    "password123", "Welcome@2024", "qwerty", "Summer2024!", "admin123",
    "P@ssw0rd", "123456789", "Tr0ub4dor&3", "letmein", "C0mpl3x!Pass99",
]


def main():
    os.makedirs(DATA_DIR, exist_ok=True)

    sha512crypt_lines = []
    md5_lines = []
    sha1_lines = []

    for user, pwd in zip(USERS, SAMPLE_PASSWORDS):
        salt = crypt.mksalt(crypt.METHOD_SHA512, rounds=5000)
        sha512crypt_lines.append(f"{user}:{crypt.crypt(pwd, salt)}")
        md5_lines.append(f"{user}:{hashlib.md5(pwd.encode()).hexdigest()}")
        sha1_lines.append(f"{user}:{hashlib.sha1(pwd.encode()).hexdigest()}")

    with open(os.path.join(DATA_DIR, "hashes_sha512crypt.txt"), "w") as f:
        f.write("\n".join(sha512crypt_lines) + "\n")

    with open(os.path.join(DATA_DIR, "hashes_md5.txt"), "w") as f:
        f.write("\n".join(md5_lines) + "\n")

    with open(os.path.join(DATA_DIR, "hashes_sha1.txt"), "w") as f:
        f.write("\n".join(sha1_lines) + "\n")

    print(f"Wrote {len(USERS)} sample hashes in 3 formats to {DATA_DIR}/")


if __name__ == "__main__":
    main()
