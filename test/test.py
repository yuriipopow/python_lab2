# test_govern.py
import unittest
from collections import defaultdict
from src.main import topo_sort, parse_graph


class TestGovernFunctions(unittest.TestCase):

    def test_parse_graph_basic(self):
        lines = ["B A", "C A", "D B"]
        graph, in_degree, nodes = parse_graph(lines)

        expected_graph = defaultdict(list, {
            'A': ['B', 'C'],
            'B': ['D']
        })
        expected_in_degree = defaultdict(int, {
            'B': 1,
            'C': 1,
            'A': 0,
            'D': 1
        })

        # Check if all nodes are found
        self.assertSetEqual(nodes, {'A', 'B', 'C', 'D'})

        # Check graph structure
        self.assertDictEqual(dict(graph), dict(expected_graph))

        # Check in-degree
        self.assertDictEqual(dict(in_degree), dict(expected_in_degree))

    def test_topo_sort_basic(self):
        lines = ["B A", "C A", "D B"]
        graph, in_degree, nodes = parse_graph(lines)
        result = topo_sort(graph, in_degree.copy(), nodes)

        # Acceptable topological order(s)
        # A must come before B and C, and B must come before D
        self.assertTrue(result.index('A') < result.index('B'))
        self.assertTrue(result.index('A') < result.index('C'))
        self.assertTrue(result.index('B') < result.index('D'))

    def test_topo_sort_single_node(self):
        lines = []
        graph, in_degree, nodes = parse_graph(lines + ["A A"])  # Self-loop
        self.assertEqual(topo_sort(graph, in_degree.copy(), nodes), [])

    def test_topo_sort_cycle(self):
        lines = ["A B", "B C", "C A"]  # Cycle
        graph, in_degree, nodes = parse_graph(lines)
        result = topo_sort(graph, in_degree.copy(), nodes)
        # If cycle exists, result will have fewer elements than total nodes
        self.assertNotEqual(len(result), len(nodes))


if __name__ == '__main__':
    unittest.main()