class MaxHeap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        self.heapify_up(len(self.heap) - 1)

    def heapify_up(self, index):
        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index] > self.heap[parent]:
                self.heap[index], self.heap[parent] = (
                    self.heap[parent], self.heap[index]
                )
                index = parent
            else:
                break

    def extract_max(self):
        if len(self.heap) == 0:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        maximum = self.heap[0]
        self.heap[0] = self.heap.pop()
        self.heapify_down(0)
        return maximum

    def heapify_down(self, index):
        size = len(self.heap)

        while True:
            largest = index
            left = 2 * index + 1
            right = 2 * index + 2

            if left < size and self.heap[left] > self.heap[largest]:
                largest = left

            if right < size and self.heap[right] > self.heap[largest]:
                largest = right

            if largest != index:
                self.heap[index], self.heap[largest] = (
                    self.heap[largest], self.heap[index]
                )
                index = largest
            else:
                break


def heap_sort(numbers):
    heap = MaxHeap()

    for num in numbers:
        heap.insert(num)

    result = []

    while len(heap.heap) > 0:
        result.append(heap.extract_max())

    result.reverse()
    return result


numbers = [4, 10, 3, 5, 1]
sorted_numbers = heap_sort(numbers)

print("Original list:", numbers)
print("Sorted list:", sorted_numbers)

# Other test cases
print("Already sorted:", heap_sort([1, 2, 3, 4, 5]))
print("Reverse sorted:", heap_sort([5, 4, 3, 2, 1]))
print("With duplicates:", heap_sort([3, 1, 3, 2, 2]))
print("Empty list:", heap_sort([]))
