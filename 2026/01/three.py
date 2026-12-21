from collections import Counter
from math import prod


def main():
    with open("ids.txt") as f:
        ids = Counter(int(line.strip()) for line in f)
    ordered_by_freq = [val for val, count in ids.most_common()]
    print(prod(ordered_by_freq[:3]))
    print(prod(ordered_by_freq[-3:]))


if __name__ == "__main__":
    main()
