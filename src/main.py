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


if __name__ == "__main__":
    matrix = read_adjacency_matrix("../islands.csv")
    total, mst_edges = prim_mst(matrix)
    print("Мінімальна довжина кабелю:", total)