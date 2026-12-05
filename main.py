from pathlib import Path


# The whole roster fits in one very crowded chat title.
def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        "Me, the Judge, and My 3,436 Co-Defendants\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
