import os

# One line the fridge posts to the family group chat.
LINE = (
    "Visit four, 2 AM: Dad bowed to the turkey leftovers, thanked them "
    "for their service, and ate the drumstick he hid from us at dinner."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
