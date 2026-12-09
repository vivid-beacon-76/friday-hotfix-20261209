from os import chmod, makedirs


PARTS = [
    "fix: 16:58 deploy double-charged 412 checkouts; ",
    "refunded, reverted, weekend saved",
]

TEXT = "".join(PARTS)


def build():
    return TEXT


def run():
    text = build()
    assert text == "fix: 16:58 deploy double-charged 412 checkouts; refunded, reverted, weekend saved"
    makedirs("/output", exist_ok=True)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
        chmod("/output/entry.txt", 0o644)
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    run()
