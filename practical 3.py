import random
import time


def heapify(arr, n, i):
    """
    Ensure the subtree rooted at index i is a valid max heap,
    where n is the size of the heap (may be smaller than len(arr)).
    """
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)   # recursively fix the affected subtree


def heap_sort(arr):
    a = arr[:]
    n = len(a)

    # Step 1: Build a max heap.
    # Start from the last non-leaf node and heapify each node going
    # upward, so every subtree becomes a valid max heap.
    for i in range(n // 2 - 1, -1, -1):
        heapify(a, n, i)

    # Step 2: Extract elements one by one from the heap.
    # The root (max) is swapped to the end, then the reduced heap
    # is re-heapified.
    for i in range(n - 1, 0, -1):
        a[0], a[i] = a[i], a[0]
        heapify(a, i, 0)

    return a



def benchmark():
    sizes = [1000, 5000, 10000, 50000]

    print(f"{'Size':<10}{'Heap Sort (s)':<18}")
    for n in sizes:
        data = [random.randint(0, 1_000_000) for _ in range(n)]
        start = time.perf_counter()
        heap_sort(data)
        elapsed = time.perf_counter() - start
        print(f"{n:<10}{elapsed:<18.6f}")


if __name__ == "__main__":
    # Quick correctness check
    sample = [13, 10, 17, 5, 9, 7, 0, 98, 20]
    print("Original :", sample)
    print("Heap Sort:", heap_sort(sample))

    print("\nBenchmark (time in seconds):\n")
    benchmark()