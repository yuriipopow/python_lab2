# heap_based_priority_queue.py

from typing import Any, List


class Node:
    def __init__(self, value: Any, priority: int) -> None:
        self.value = value
        self.priority = priority

    def __lt__(self, other: "Node") -> bool:
        return self.priority > other.priority

    def __repr__(self) -> str:
        return f"Node(value={self.value}, priority={self.priority})"


class PriorityQueue:
    def __init__(self) -> None:
        self.heap: List[Node] = []

    def _parent(self, index: int) -> int:
        return (index - 1) // 2

    def _left_child(self, index: int) -> int:
        return 2 * index + 1

    def _right_child(self, index: int) -> int:
        return 2 * index + 2

    def _heapify_up(self, index: int) -> None:
        while index > 0 and self.heap[index] < self.heap[self._parent(index)]:
            self.heap[index], self.heap[self._parent(index)] = self.heap[self._parent(index)], self.heap[index]
            index = self._parent(index)

    def _heapify_down(self, index: int) -> None:
        size = len(self.heap)
        while True:
            left = self._left_child(index)
            right = self._right_child(index)
            largest = index

            if left < size and self.heap[left] < self.heap[largest]:
                largest = left
            if right < size and self.heap[right] < self.heap[largest]:
                largest = right

            if largest != index:
                self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
                index = largest
            else:
                break

    def insert(self, value: Any, priority: int) -> None:
        new_node = Node(value, priority)
        self.heap.append(new_node)
        self._heapify_up(len(self.heap) - 1)

    def pop(self) -> Node:
        if not self.heap:
            raise IndexError("Incorrect index for pop")

        top = self.heap[0]
        last = self.heap.pop()

        if self.heap:
            self.heap[0] = last
            self._heapify_down(0)

        return top

    def peek(self) -> Node:
        if not self.heap:
            raise IndexError("Черга порожня")
        return self.heap[0]

    def __repr__(self) -> str:
        return f"PriorityQueue({self.heap})"


