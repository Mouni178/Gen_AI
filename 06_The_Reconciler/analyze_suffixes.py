import pandas as pd
import re
from collections import Counter

df_a = pd.read_csv("register_a.csv")
df_b = pd.read_csv("register_b.csv")

all_names = pd.concat([df_a["name"], df_b["name"]]).dropna()

legal_suffixes = [
    "gmbh", "sarl", "bv", "ag", "sa", "llc",
    "ltd", "limited", "plc", "inc", "incorporated",
    "corp", "corporation", "pte ltd", "pty ltd",
    "pvt ltd", "private limited", "co ltd",
    "kg", "oy", "ab", "nv", "spa", "srl"
]

counts = Counter()

for name in all_names:
    name = str(name).casefold()
    name = re.sub(r"[^\w\s]", " ", name)
    name = re.sub(r"\s+", " ", name).strip()

    for suffix in legal_suffixes:
        if name.endswith(suffix):
            counts[suffix] += 1

print("\n========== LEGAL SUFFIX FREQUENCIES ==========")

for suffix, count in counts.most_common():
    print(f"{suffix:20} : {count}")