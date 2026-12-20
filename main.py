import os

ENTRY = (
    "When the Wi-Fi dies, we lie on the floor under the ceiling fan, "
    "the only loading icon in the house still spinning like it believes in us.\n"
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
