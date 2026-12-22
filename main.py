"""Phone at three percent entry."""

ENTRY = "At 3%, I used my last power to send Sarah your 'five minutes away' screenshot; she replied 'from the couch?'"


def main():
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
