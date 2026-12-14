import os

NOTE = (
    "Morning, love: coffee's on. You don't need the 'I'm fine' face — "
    "I like the sleepy one. Also, that's my toothbrush. Again."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(NOTE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
