"""Entry: a confident bus sets a boundary with its backup-plan passenger."""

import os

ENTRY = (
    "Yes, I saw you — and drove right past your stop — because you "
    "only wave me down when your car breaks down, so today, tank "
    "full, bus full, six minutes early, I finally set a boundary."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
