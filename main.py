import os

# One line, at most 140 characters, in the Moon's voice reviewing Earth.
ENTRY = "For 4 billion years I kept your tides on time; you left 6 flags, 96 bags of waste, and lasers to measure me drifting 3.8 cm away yearly."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)

if __name__ == "__main__":
    main()
