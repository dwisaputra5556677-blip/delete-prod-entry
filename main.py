import os
ENTRY = "Terribly sorry \u2014 production has been deleted; please accept this apology, a restore from backup, and my resignation from the DELETE key."
def validate(entry):
    assert 1 <= len(entry) <= 200, "gate 1-200 chars"
    assert entry.strip(), "not blank"

validate(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
