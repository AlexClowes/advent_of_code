from itertools import combinations


def count_squares(trees):
    seen = set()
    total = 0
    for a, b in combinations(sorted(trees), 2):
        disp = (a[1] - b[1], b[0] - a[0])
        c = (a[0] + disp[0], a[1] + disp[1])
        d = (b[0] + disp[0], b[1] + disp[1])
        if c in trees and d in trees and tuple(sorted((a, b, c, d))) not in seen:
            total += 1
            seen.add(tuple(sorted((a, b, c, d))))
    return total


def main():
    with open("treemap.txt") as f:
        trees = {(i, j) for i, line in enumerate(f) for j, char in enumerate(line.strip()) if char == "#"}

    print(count_squares(trees))


if __name__ == "__main__":
    main()
