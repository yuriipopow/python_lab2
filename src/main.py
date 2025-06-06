# govern.py
from collections import defaultdict, deque

def parse_graph(lines):
    graph = defaultdict(list)
    in_degree = defaultdict(int)
    nodes = set()

    for line in lines:
        a, b = line.split()
        graph[b].append(a)
        in_degree[a] += 1
        nodes.add(a)
        nodes.add(b)

    for node in nodes:
        in_degree.setdefault(node, 0)

    return graph, in_degree, nodes

def topo_sort(graph, in_degree, nodes):
    queue = deque([node for node in nodes if in_degree[node] == 0])
    result = []
    while queue:
        node = queue.popleft()
        result.append(node)
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    return result

def main():
    with open('../govern.in', 'r') as f:
        lines = [line.strip() for line in f if line.strip()]

    graph, in_degree, nodes = parse_graph(lines)
    result = topo_sort(graph, in_degree, nodes)

    with open('../govern.out', 'w') as f:
        for doc in result:
            f.write(doc + '\n')

if __name__ == '__main__':
    main()