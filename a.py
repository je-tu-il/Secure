from pathlib import Path
import random

DIR = Path(__file__).resolve().parent
input_path = DIR / "eff_large_wordlist.txt"
output_path = DIR / "eff_large_wordlist_shuffled.txt"

with open(input_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

numbers = []
words = []

for line in lines:
    parts = line.strip().split()
    if len(parts) >= 2:
        numbers.append(parts[0])
        words.append(" ".join(parts[1:]))

random.shuffle(words)

with open(output_path, 'w', encoding='utf-8') as f:
    for num, word in zip(numbers, words):
        f.write(f"{num}\t{word}\n")