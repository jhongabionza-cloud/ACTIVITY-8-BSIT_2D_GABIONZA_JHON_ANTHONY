class MinHeap:
    def __init__(self):
        self.heap = []

    def size(self):
        return len(self.heap)

    def insert(self, value):
        self.heap.append(value)
        self.heapify_up(len(self.heap) - 1)

    def heapify_up(self, index):
        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index] < self.heap[parent]:
                self.heap[index], self.heap[parent] = (
                    self.heap[parent], self.heap[index]
                )
                index = parent
            else:
                break

    def extract_min(self):
        if len(self.heap) == 0:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        minimum = self.heap[0]
        self.heap[0] = self.heap.pop()
        self.heapify_down(0)
        return minimum

    def heapify_down(self, index):
        size = len(self.heap)

        while True:
            smallest = index
            left = 2 * index + 1
            right = 2 * index + 2

            if left < size and self.heap[left] < self.heap[smallest]:
                smallest = left

            if right < size and self.heap[right] < self.heap[smallest]:
                smallest = right

            if smallest != index:
                self.heap[index], self.heap[smallest] = (
                    self.heap[smallest], self.heap[index]
                )
                index = smallest
            else:
                break


def kth_largest(numbers, k):
    if k < 1 or k > len(numbers):
        return None

    heap = MinHeap()

    for num in numbers:
        heap.insert(num)

        # Keep only k values in the heap.
        if heap.size() > k:
            heap.extract_min()

    # The smallest value in these k largest values is kth largest.
    return heap.heap[0]


numbers = [7, 10, 4, 3, 20, 15]
k = 3

answer = kth_largest(numbers, k)
check = sorted(numbers, reverse=True)[k - 1]

print("Numbers:", numbers)
print("K:", k)
print("Kth largest:", answer)
print("Check using sorting:", check)
