from itertools import cycle


def program_distance(program):
    waypoints = enumerate(cycle("roygbv"))
    distance, waypoint = next(waypoints)
    for instruction in program:
        distance, waypoint = next(waypoints)
        while waypoint != instruction:
            distance, waypoint = next(waypoints)
    return distance


def main():
    with open("program.txt") as f:
        program = f.read().strip()
    print(program_distance(program))


if __name__ == "__main__":
    main()
