vertices = ["A", "B", "C", "D", "E", "F", "G"]
edges = [
    ("A", "B"), ("A", "C"),
    ("B", "D"), ("C", "D"),
    ("C", "E"), ("D", "E"),
    ("E", "F"), ("E", "C"),
]


def find_cycle(graph):
    state = {v: 0 for v in graph}
    path = []

    def dfs(u):
        state[u] = 1
        path.append(u)
        for v in graph[u]:
            if state[v] == 1:
                cycle_start = path.index(v)
                return path[cycle_start:] + [v]
            if state[v] == 0:
                res = dfs(v)
                if res:
                    return res
        path.pop()
        state[u] = 2
        return None

    for node in graph:
        if state[node] == 0:
            cycle = dfs(node)
            if cycle:
                return cycle
    return None

def main():
    adj_list = {v: [] for v in vertices}
    for u, v in edges:
        adj_list[u].append(v)

    for k, v in adj_list.items():
        print(f"{k}: {v}")


    n = len(vertices)
    idx = {v: i for i, v in enumerate(vertices)}
    adj_matrix = [[0] * n for _ in range(n)]

    for u, v in edges:
        adj_matrix[idx[u]][idx[v]] = 1

    print(" ", " ".join(vertices))
    for i, row in enumerate(adj_matrix):
        print(f"{vertices[i]}", " ".join(map(str, row)))

    out_degree_C = len(adj_list["C"])
    in_degree_C = sum(1 for u, v in edges if v == "C")
    print(f"C: входящих = {in_degree_C}, исходящих = {out_degree_C}")


    isolated = [
        v for v in vertices
        if len(adj_list[v]) == 0 and all(v not in neighbors for neighbors in adj_list.values())
    ]
    print(f"Изолированные вершины: {isolated}")


    cycle = find_cycle(adj_list)
    print(f"Цикл: {' '.join(cycle) if cycle else 'None'}")

if __name__ == "__main__":
    main()