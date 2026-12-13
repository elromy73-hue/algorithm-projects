class Task:
    def __init__(self, name, priority, arrival=0):
        self.name = name
        self.priority = priority
        self.arrival = arrival


class TaskScheduler:
    def __init__(self):
        self.heap = []
        self.counter = 0

    def __len__(self):
        return len(self.heap)

    def _higher(self, i, j):
        a, b = self.heap[i], self.heap[j]
        return (a.priority, -a.arrival) > (b.priority, -b.arrival)

    def _swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            if not self._higher(i, parent):
                break
            self._swap(i, parent)
            i = parent

    def _sift_down(self, i):
        size = len(self.heap)
        while True:
            largest = i
            for child in (2 * i + 1, 2 * i + 2):
                if child < size and self._higher(child, largest):
                    largest = child
            if largest == i:
                return
            self._swap(i, largest)
            i = largest

    def insert(self, name, priority):
        task = Task(name, priority, self.counter)
        self.counter += 1
        self.heap.append(task)
        self._sift_up(len(self.heap) - 1)
        return task

    def extract_max(self):
        if not self.heap:
            raise IndexError("no tasks left")
        self._swap(0, len(self.heap) - 1)
        task = self.heap.pop()
        self._sift_down(0)
        return task

    def increase_priority(self, task, new_priority):
        if new_priority < task.priority:
            raise ValueError("new priority is lower than current one")
        i = self.heap.index(task)
        task.priority = new_priority
        self._sift_up(i)

    def age(self, limit=5, boost=1):
        for task in list(self.heap):
            if self.counter - task.arrival > limit:
                self.increase_priority(task, task.priority + boost)
