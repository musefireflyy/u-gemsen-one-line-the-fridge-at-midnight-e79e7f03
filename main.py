import os

LINE = (
    "At midnight I open the fridge like it might have restocked itself "
    "out of pity — it hasn't, but the pickle jar and I now share a "
    "disappointed silence."
)


def main():
    # Honour the harness mount when present; fall back to the literal path.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
