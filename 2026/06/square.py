from collections import defaultdict, deque


def get_distances(graph):
    distances = defaultdict(dict)

    for start in graph.keys():
        seen = set()
        q = deque([(start, 0)])
        while q:
            node, dist = q.popleft()
            if node in seen:
                continue
            seen.add(node)
            distances[start][node] = distances[node][start] = dist
            for adj in graph[node] - seen:
                q.append((adj, dist + 1))

    return distances


def manhattan_circle(x, y, d):
    return {
        (x + dx, y + s * (d - abs(dx)))
        for dx in range(-d, d + 1)
        for s in (1, -1)
    }


def try_locate(node, graph, distances, known_locations):
    location = dict(known_locations)

    def locate(node):
        candidates = None
        for other, position in location.items():
            if candidates is None:
                candidates = manhattan_circle(*position, distances[node][other])
            else:
                candidates &= manhattan_circle(*position, distances[node][other])
            if len(candidates) == 1:
                return candidates.pop()
        return None

    stuck = False
    while not stuck:
        stuck = True
        for unlocated in graph.keys() - location.keys():
            if loc := locate(unlocated):
                if unlocated == node:
                    return loc
                stuck = False
                location[unlocated] = loc


def main():
    graph = defaultdict(set)
    with open("manual.txt") as f:
        for line in f:
            source, destinations = line.strip().split("-")
            for destination in destinations.split(","):
                graph[source].add(destination)
                graph[destination].add(source)

    distances = get_distances(graph)

    print(min(graph, key=lambda node: max(distances[node].values())))

    known_locations = (
        ("1", (47, 30)),
        ("2", (29, 59)),
        ("3", (56, 35)),
    )
    print(*try_locate("2026", graph, distances, known_locations), sep=",")


if __name__ == "__main__":
    main()
