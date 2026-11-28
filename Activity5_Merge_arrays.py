import heapq

def merge_arrays(arrays):
    min_heap = []

    # Put the first number of each array into the heap.
    for array_index in range(len(arrays)):
        if len(arrays[array_index]) > 0:
            first_number = arrays[array_index][0]
            heapq.heappush(min_heap, (first_number, array_index, 0))

    result = []

    while len(min_heap) > 0:
        value, array_index, position = heapq.heappop(min_heap)
        result.append(value)

        # Add the next number from the same array.
        next_position = position + 1

        if next_position < len(arrays[array_index]):
            next_value = arrays[array_index][next_position]
            heapq.heappush(
                min_heap,
                (next_value, array_index, next_position)
            )

    return result


arrays = [
    [1, 4, 7],
    [2, 5],
    [3, 6, 8, 9]
]

merged = merge_arrays(arrays)

print("Arrays:", arrays)
print("Merged array:", merged)
print("Is sorted:", merged == sorted(merged))
