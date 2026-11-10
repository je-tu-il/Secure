# -*- coding: utf-8 -*-
"""Secure Diceware Passphrase & Entropy Engine"""
import secrets, math

def generate_diceware_passphrase(wordlist, word_count=5):
    if not wordlist:
        wordlist = ["correct", "horse", "battery", "staple", "cipher", "shield", "galaxy"]
    selected = [secrets.choice(wordlist) for _ in range(word_count)]
    entropy_bits = word_count * math.log2(len(wordlist))
    return {
        "passphrase": " ".join(selected),
        "word_count": word_count,
        "entropy_bits": round(entropy_bits, 1),
        "strength": "Excellente" if entropy_bits >= 64 else "Moyenne"
    }
