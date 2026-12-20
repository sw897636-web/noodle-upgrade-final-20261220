import os

SENTENCE = "Fry an egg until its edges turn lacy-crisp, lay it on the instant noodles, and break the molten yolk so it sauces every strand gold."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(output_dir, exist_ok=True)
entry_path = os.path.join(output_dir, "entry.txt")
handle = open(entry_path, "w", encoding="utf-8")
assert len(SENTENCE) <= 180, "entry exceeds the 180-character limit"
handle.write(SENTENCE + "\n")
handle.close()
print("wrote", entry_path, len(SENTENCE), "characters")
