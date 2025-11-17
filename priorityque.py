class Task:
    def __init__(self, task_id, priority, arrival_time=None, deadline=None):
        self.task_id = task_id
        self.priority = priority
        self.arrival_time = arrival_time
        self.deadline = deadline

    def __repr__(self):
        return f"Task(ID={self.task_id}, priority={self.priority})"


class PriorityQueue:
    def __init__(self):
        self.heap = []               # array-based min-heap
        self.position_map = {}       # task_id → index in heap

    def is_empty(self):
        return len(self.heap) == 0

    def _swap(self, i, j):
        self.position_map[self.heap[i].task_id], self.position_map[self.heap[j].task_id] = j, i
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def _heapify_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self.heap[index].priority < self.heap[parent].priority:  # min-heap condition
                self._swap(index, parent)
                index = parent
            else:
                break

    def _heapify_down(self, index):
        size = len(self.heap)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index

            if left < size and self.heap[left].priority < self.heap[smallest].priority:
                smallest = left
            if right < size and self.heap[right].priority < self.heap[smallest].priority:
                smallest = right

            if smallest != index:
                self._swap(index, smallest)
                index = smallest
            else:
                break

    def insert(self, task):
        self.heap.append(task)
        index = len(self.heap) - 1
        self.position_map[task.task_id] = index
        self._heapify_up(index)

    def extract_min(self):
        if self.is_empty():
            return None

        root = self.heap[0]
        last = self.heap.pop()

        if not self.is_empty():
            self.heap[0] = last
            self.position_map[last.task_id] = 0
            self._heapify_down(0)

        del self.position_map[root.task_id]
        return root

    def change_priority(self, task_id, new_priority):
        if task_id not in self.position_map:
            return

        index = self.position_map[task_id]
        old_priority = self.heap[index].priority
        self.heap[index].priority = new_priority

        if new_priority < old_priority:
            self._heapify_up(index)
        else:
            self._heapify_down(index)

if __name__ == "__main__":
    pq = PriorityQueue()

    pq.insert(Task(1, 5))
    pq.insert(Task(2, 3))
    pq.insert(Task(3, 9))
    pq.insert(Task(4, 1))

    print("Extracted:", pq.extract_min())  # priority 1
    print("Extracted:", pq.extract_min())  # priority 3

    pq.insert(Task(5, 2))
    pq.change_priority(5, 0)

    print("Extracted:", pq.extract_min())  # priority 0
