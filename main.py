from pathlib import Path

ENTRY = (
    "Monday strolled in at 6 a.m., ordered my alarm clock medium-rare "
    "off the nightstand menu, and left a terrible tip on my pillow."
)

out_path = Path("/output/entry.txt")
out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(ENTRY + "\n", encoding="ascii")
print(ENTRY)
