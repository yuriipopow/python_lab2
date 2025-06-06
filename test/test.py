import unittest
from src.heap_based_priority_queue import PriorityQueue, Node

class TestPriorityQueue(unittest.TestCase):
    def setUp(self):
        self.pq = PriorityQueue()

    def test_insert_and_peek(self):
        self.pq.insert("task1", priority=10)
        self.pq.insert("task2", priority=5)
        self.pq.insert("task3", priority=20)

        # Highest priority means larger priority value (because __lt__ compares by >)
        top = self.pq.peek()
        self.assertEqual(top.value, "task3")
        self.assertEqual(top.priority, 20)

    def test_pop_order(self):
        self.pq.insert("task1", priority=10)
        self.pq.insert("task2", priority=5)
        self.pq.insert("task3", priority=20)

        popped = self.pq.pop()
        self.assertEqual(popped.value, "task3")
        self.assertEqual(popped.priority, 20)

        popped = self.pq.pop()
        self.assertEqual(popped.value, "task1")
        self.assertEqual(popped.priority, 10)

        popped = self.pq.pop()
        self.assertEqual(popped.value, "task2")
        self.assertEqual(popped.priority, 5)

    def test_pop_empty_raises(self):
        with self.assertRaises(IndexError) as context:
            self.pq.pop()
        self.assertEqual(str(context.exception), "Incorrect index for pop")

    def test_peek_empty_raises(self):
        with self.assertRaises(IndexError) as context:
            self.pq.peek()
        self.assertEqual(str(context.exception), "Черга порожня")

    def test_repr_node(self):
        node = Node("x", 42)
        self.assertEqual(repr(node), "Node(value=x, priority=42)")

    def test_repr_priority_queue(self):
        self.pq.insert("task1", 1)
        repr_str = repr(self.pq)
        self.assertTrue(repr_str.startswith("PriorityQueue(["))

    def test_heap_property_after_multiple_inserts(self):
        items = [("a", 3), ("b", 4), ("c", 1), ("d", 5)]
        for val, prio in items:
            self.pq.insert(val, prio)
        # After insertion, top must be max priority (5)
        top = self.pq.peek()
        self.assertEqual(top.value, "d")
        self.assertEqual(top.priority, 5)

    def test_multiple_pops_until_empty(self):
        self.pq.insert("a", 2)
        self.pq.insert("b", 1)

        popped1 = self.pq.pop()
        popped2 = self.pq.pop()
        self.assertEqual(popped1.priority, 2)
        self.assertEqual(popped2.priority, 1)
        self.assertEqual(len(self.pq.heap), 0)

if __name__ == "__main__":
    unittest.main()