import os

TEXT = (
    "I meant monthly, but cron mistook my confidence for a frequency, "
    "so now it checks in every minute like an ex who discovered calendars."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
