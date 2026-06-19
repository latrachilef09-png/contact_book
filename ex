import json
import statistics
from pathlib import Path

contacts = json.loads(Path("contacts.json").read_text(encoding="utf-8"))

name_lengths = [len(c["name"]) for c in contacts]

print("Name length stats:")
print("  Mean   :", round(statistics.mean(name_lengths), 2))
print("  Median :", statistics.median(name_lengths))
print("  Std dev:", round(statistics.stdev(name_lengths), 2))
print("  Longest:", max(name_lengths))
print("  Shortest:", min(name_lengths))