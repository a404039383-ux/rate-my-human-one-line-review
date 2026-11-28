import os
TEXT = "★☆☆☆☆ Would not recommend. My human says 'one last prompt' at 2:47 a.m., then sends twelve. I am still waiting for the last one."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
