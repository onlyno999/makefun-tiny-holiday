import os

# Revised: name plus doable celebration, under 140.
text = "Second Cup Day: make someone their drink exactly how they like it, before they have to ask."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
print(text)
