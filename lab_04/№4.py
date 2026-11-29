from collections import deque

vertices = ["A", "B", "C", "D", "E", "F", "G"]
edges = [
    ("A", "B"), ("A", "C"),
    ("B", "D"), ("C", "D"),
    ("C", "E"), ("D", "E"),
    ("E", "F"), ("E", "C"),
]

def shortest_path(graph, start, end):
    if start not in graph or end not in graph:
        return None
    if start == end:
        return [start]

    queue = deque([(start, [start])])
    visited = {start}

    while queue:
        current, path = queue.popleft()

        for neighbor in graph[current]:
            if neighbor == end:
                return path + [neighbor]
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None

def main():
    adj_list = {v: [] for v in vertices}
    for u, v in edges:
        adj_list[u].append(v)
    af = shortest_path(adj_list, "A", "F")
    print(f"A -> F: {af}, переходов: {len(af) - 1 if af else None}")
    print(f"A -> G: {shortest_path(adj_list, 'A', 'G')}")
    print(f"F -> A: {shortest_path(adj_list, 'F', 'A')}")

if __name__ == "__main__":
    main()
