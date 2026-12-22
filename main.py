import os

ENTRY = (
    "For breakfast, scatter Parmesan in a hot pan, crack one egg onto it, "
    "and fry two minutes: lacy, salty cheese crust, crisp edges, "
    "and a molten jammy yolk to break."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
