import codecs

def main():
    original_total = 0
    decoded_total = 0
    encoded_total = 0

    with open("input.txt") as f:
        for line in f:
            line = line.strip()

            original_total += len(line)

            decoded = codecs.decode(line[1:-1], "unicode_escape")
            decoded_total += len(decoded)

            encoded = '"' + line.replace('\\', '\\\\').replace('"', '\\"') + '"'
            encoded_total += len(encoded)

    print("Part 1:", original_total - decoded_total)
    print("Part 2:", encoded_total - original_total)


if __name__ == "__main__":
    main()