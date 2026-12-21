def compute_distance(program):
    def pos(char):
        return "roygbv".index(char)

    def dist(a, b):
        return (a - b - 1) % 6 + 1

    distance = dist(0, pos(program[0]))
    for prev, nxt in zip(program, program[1:]):
        distance += dist(pos(nxt), pos(prev))
    return distance


def reorder_prog(program):
    return sorted(program, key="rvbgyo".index)


def main():
    with open("program.txt") as f:
        program = f.read().strip()
    print(compute_distance(reorder_prog(program)))


if __name__ == "__main__":
    main()
