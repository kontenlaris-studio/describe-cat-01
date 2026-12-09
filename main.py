import os

LINE = "My orange tabby wakes me at 4 a.m. by kneading my chest for nine minutes, then knocks my glasses off the nightstand like rent is due."


def main():
    if not 1 <= len(LINE) <= 200 or "\n" in LINE:
        raise ValueError("entry must be a single line of 1-200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
