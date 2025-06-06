from heap_based_priority_queue import  *

if __name__ == "__main__":
    queue = PriorityQueue()
    queue.insert("task1", 3)
    queue.insert("task2", 2)
    queue.insert("task3", 5)
    queue.insert("task4", 6)
    print(queue)
