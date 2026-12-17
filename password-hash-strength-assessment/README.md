# Password-Hash Strength Assessment

Academic cybersecurity lab project: a dictionary-based password-auditing
exercise run entirely inside an **isolated, offline lab environment**
against **synthetic sample hashes**, comparing password strength and
hash-algorithm resistance against NIST SP 800-63B / OWASP guidance.

> ⚠️ **Scope & ethics:** All usernames, passwords, and hashes in this repo
> are synthetic data generated solely for this exercise. Nothing here was
> run against real systems, real credentials, or any third party. Do not
> point these scripts at production systems or real user data.

## Project structure

```
.
├── scripts/
│   ├── generate_hashes.py        # Creates the synthetic sample hash sets
│   ├── run_dictionary_attack.sh  # Wraps John the Ripper against the hashes
│   ├── hash_speed_compare.py     # Benchmarks MD5/SHA-1 vs salted SHA-512crypt
│   └── make_screenshot.py        # Renders terminal-style screenshot images
├── data/
│   ├── test_dictionary.txt       # 34-word sample wordlist
│   ├── hashes_sha512crypt.txt    # Salted, 5000-round SHA-512crypt hashes
│   ├── hashes_md5.txt            # Unsalted MD5 hashes
│   └── hashes_sha1.txt           # Unsalted SHA-1 hashes
├── screenshots/                  # Captured output from the exercise (Figures 1-4)
└── README.md
```

## Requirements

- Python 3
- [John the Ripper](https://www.openwall.com/john/) (`sudo apt-get install -y john`)

## Usage

```bash
# 1. Generate the synthetic sample hash sets
python3 scripts/generate_hashes.py

# 2. Run the dictionary attack against the SHA-512crypt sample hashes
./scripts/run_dictionary_attack.sh

# 3. Compare raw dictionary-match speed across hash algorithms
python3 scripts/hash_speed_compare.py
```

## Results summary

| Hash format | Salted? | Iterations | Dictionary speed | Cracked |
|---|---|---|---|---|
| MD5 (raw) | No | 1 | ~17.4M guesses/sec | 8/10 |
| SHA-1 (raw) | No | 1 | ~14.5M guesses/sec | 8/10 |
| SHA-512crypt ($6$) | Yes (per-hash) | 5,000 | ~739 candidates/sec | 8/10 |

8 of 10 synthetic sample passwords were recovered instantly regardless of
hash algorithm, because they matched common/weak patterns in the test
dictionary. The two passphrase-style passwords (`Tr0ub4dor&3`,
`C0mpl3x!Pass99`) resisted every attack attempted. This confirms that
**password strength (length + unpredictability) matters more than hash
algorithm choice for resisting a given attack**, while a slow, salted KDF
still raises the attacker's per-guess cost by orders of magnitude.

## Recommendations

- Store credentials with a modern, slow, salted KDF — **Argon2id** (preferred), scrypt, or bcrypt — never raw MD5/SHA-1/SHA-256.
- Enforce a minimum passphrase length (NIST SP 800-63B: ≥8, 12+ encouraged) over rigid composition rules.
- Screen new passwords against a breached/common-password list at creation time.
- Increase KDF cost factors periodically as hardware improves.
- Add account-level protections (rate limiting, MFA, anomaly-based lockout).

## Report

The full write-up (objective, methodology, analysis, and screenshots) is
in `Password-Hash_Strength_Assessment.docx` in the project root.

## Author

Abhay Pratap Singh — B.Tech CSE (AI & ML), 2nd Year, ABES Engineering College, Ghaziabad
