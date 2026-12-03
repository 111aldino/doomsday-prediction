import os

ENTRY = (
    "February 29, 2028: Leap Day's union files a grievance for three years "
    "of unpaid non-existence and walks out, taking the calendar and causality with it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
