#!/usr/bin/env bash
# run_dictionary_attack.sh
# --------------------------------------------------------------------------
# Runs John the Ripper in dictionary mode against the sample SHA-512crypt
# hash file using the test dictionary, then prints all recovered creds.
#
# Requirements:
#   sudo apt-get install -y john
#
# Usage:
#   ./scripts/run_dictionary_attack.sh
# --------------------------------------------------------------------------
set -euo pipefail

cd "$(dirname "$0")/.."

HASH_FILE="data/hashes_sha512crypt.txt"
DICT_FILE="data/test_dictionary.txt"

if ! command -v john >/dev/null 2>&1; then
    echo "John the Ripper not found. Install it with: sudo apt-get install -y john" >&2
    exit 1
fi

echo "=== Running dictionary attack: $DICT_FILE -> $HASH_FILE ==="
john --format=crypt --wordlist="$DICT_FILE" "$HASH_FILE"

echo
echo "=== Recovered credentials ==="
john --format=crypt --show "$HASH_FILE"
