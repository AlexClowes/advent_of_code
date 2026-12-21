def count_squares(trees):
    h, w = len(trees), len(trees[0])
    total = 0
    for i in range(h):
        for j in range(w):
            if not trees[i][j]:
                continue
            for k in range(1, min(h - i, w - j)):
                if (trees[i + k][j] and trees[i][j + k] and trees[i + k][j + k]):
                    total += 1
    return total


def main():
    with open("treemap.txt") as f:
        trees = [[char == "#" for char in line.strip()] for line in f]

    print(count_squares(trees))


if __name__ == "__main__":
    main()
