import csv
import heapq
import matplotlib.pyplot as plt
import networkx as nx

def read_adjacency_matrix(filename: str) -> list[list[float]]:
    with open(filename, newline='') as csvfile:
        return [
            [float(val) if val.lower() != 'inf' else float('inf') for val in row]
            for row in csv.reader(csvfile)
        ]

def prim_mst(matrix: list[list[float]]) -> tuple[float, list[tuple[int, int, float]]]:
    n = len(matrix)
    visited = [False] * n
    min_edge = [float('inf')] * n
    min_edge[0] = 0
    parent = [-1] * n
    heap = [(0, 0)]
    total_weight = 0
    mst_edges = []

    while heap:
        weight, u = heapq.heappop(heap)
        if visited[u]:
            continue
        visited[u] = True
        total_weight += weight

        if parent[u] != -1:
            mst_edges.append((parent[u], u, weight))

        for v, edge_weight in enumerate(matrix[u]):
            if not visited[v] and edge_weight < min_edge[v]:
                min_edge[v] = edge_weight
                parent[v] = u
                heapq.heappush(heap, (edge_weight, v))

    return total_weight, mst_edges

def draw_graph(matrix: list[list[float]], mst_edges: list[tuple[int, int, float]]):
    n = len(matrix)
    G = nx.Graph()
    pos = nx.spring_layout(range(n), seed=32)

    for u in range(n):
        for v in range(u + 1, n):
            weight = matrix[u][v]
            if weight != float('inf'):
                G.add_edge(u, v, weight=weight)

    plt.figure(figsize=(12, 5))

    plt.subplot(1, 2, 1)
    nx.draw(G, pos, with_labels=True, node_color='lightblue', edge_color='gray', node_size=800)
    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
    plt.title("Початковий граф")

    mst_G = nx.Graph()
    for u, v, weight in mst_edges:
        mst_G.add_edge(u, v, weight=weight)

    plt.subplot(1, 2, 2)
    nx.draw(mst_G, pos, with_labels=True, node_color='lightgreen', edge_color='green', node_size=800, width=2)
    labels = nx.get_edge_attributes(mst_G, 'weight')
    nx.draw_networkx_edge_labels(mst_G, pos, edge_labels=labels)
    plt.title("Мінімальне кістякове дерево (MST)")

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    matrix = read_adjacency_matrix("islands.csv")
    total, mst_edges = prim_mst(matrix)
    print("Мінімальна довжина кабелю:", total)
    draw_graph(matrix, mst_edges)