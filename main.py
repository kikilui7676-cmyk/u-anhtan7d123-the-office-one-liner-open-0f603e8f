import os

JOKE = "Monday, 9:04. My manager: 'Quick sync?' Me: 'Sure.' Him: 'It's a follow-up to Friday's sync.' My calendar quietly closed its own laptop."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
