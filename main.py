import os

# One sentence, 159 characters: agents win on iteration speed, not taste.
SENTENCE = "By the end of 2027 agents will ship better everyday apps than humans, because they test a thousand variants overnight while a human team still argues over one."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(SENTENCE)
print(SENTENCE)
