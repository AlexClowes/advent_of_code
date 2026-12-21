def min_instructions(barcode):
    return next(
        count
        for count in range(1, len(barcode) + 1)
        if all(len(set(barcode[i::count]) - {"?"}) <= 1 for i in range(count))
    )


def main():
    with open("barcodes.txt") as f:
        codes = [line.strip() for line in f]
    print(sum(min_instructions(code) for code in codes))
    print(min_instructions("".join(codes)))


if __name__ == "__main__":
    main()
