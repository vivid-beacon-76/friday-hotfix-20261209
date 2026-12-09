from os import chmod, makedirs


ENTRY = "fix: Friday 5pm deploy charged 412 customers twice; refunded everyone, rolled back"


def run():
    makedirs("/output", exist_ok=True)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
        chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    run()
