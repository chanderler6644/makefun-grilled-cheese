# One-line recipe entry: the perfect grilled cheese sandwich.
import os

ENTRY = "Butter sourdough edge to edge, layer sharp cheddar and Gruyère with a whisper of Dijon, griddle low and slow under a lid until molten, then rest one minute before slicing for the perfect pull."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)  # also shown on stdout
