"""
Sorting Algorithms: Implementation and Time Complexity Analysis
=================================================================

Algorithms covered: Bubble Sort, Selection Sort, Insertion Sort,
Merge Sort, Quick Sort.

Each function sorts a list of comparable elements in ascending order.
At the bottom, a benchmark compares actual running times on random
input of increasing size.
"""

import random
import time


# -------------------------------------------------------------------
# 1. BUBBLE SORT
# -------------------------------------------------------------------
# Idea: repeatedly swap adjacent elements if they are in the wrong order.
# Time Complexity:
#   Best  : O(n)    -> when list is already sorted (with early-stop flag)
#   Avg   : O(n^2)
#   Worst : O(n^2)
# Space Complexity: O(1)  (in-place)
# Stable: Yes
def bubble_sort(arr):
    a = arr[:]
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:      # already sorted, stop early
            break
    return a


# -------------------------------------------------------------------
# 2. SELECTION SORT
# -------------------------------------------------------------------
# Idea: repeatedly find the minimum from the unsorted part and put it
# at the beginning.
# Time Complexity:
#   Best  : O(n^2)
#   Avg   : O(n^2)
#   Worst : O(n^2)
# Space Complexity: O(1)  (in-place)
# Stable: No (can be made stable with extra work)
def selection_sort(arr):
    a = arr[:]
    n = len(a)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        if min_idx != i:
            a[i], a[min_idx] = a[min_idx], a[i]
    return a


# -------------------------------------------------------------------
# 3. INSERTION SORT
# -------------------------------------------------------------------
# Idea: build the sorted list one element at a time by inserting each
# new element into its correct position among the already-sorted part.
# Time Complexity:
#   Best  : O(n)     -> nearly sorted input
#   Avg   : O(n^2)
#   Worst : O(n^2)
# Space Complexity: O(1)  (in-place)
# Stable: Yes
def insertion_sort(arr):
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


# -------------------------------------------------------------------
# 4. MERGE SORT
# -------------------------------------------------------------------
# Idea: divide the list into halves, sort each half recursively, then
# merge the two sorted halves.
# Time Complexity:
#   Best  : O(n log n)
#   Avg   : O(n log n)
#   Worst : O(n log n)
# Space Complexity: O(n)  (needs auxiliary arrays for merging)
# Stable: Yes
def merge_sort(arr):
    a = arr[:]
    if len(a) <= 1:
        return a

    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])

    return _merge(left, right)


def _merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# -------------------------------------------------------------------
# 5. QUICK SORT
# -------------------------------------------------------------------
# Idea: pick a pivot, partition the list into elements smaller and
# larger than the pivot, then recursively sort each partition.
# Time Complexity:
#   Best  : O(n log n)
#   Avg   : O(n log n)
#   Worst : O(n^2)   -> occurs with poor pivot choices (e.g. already
#                       sorted array with first-element pivot)
# Space Complexity: O(log n) average (recursion stack); worst O(n)
# Stable: No
def quick_sort(arr):
    a = arr[:]
    _quick_sort_helper(a, 0, len(a) - 1)
    return a


def _quick_sort_helper(a, low, high):
    if low < high:
        pivot_idx = _partition(a, low, high)
        _quick_sort_helper(a, low, pivot_idx - 1)
        _quick_sort_helper(a, pivot_idx + 1, high)


def _partition(a, low, high):
    pivot = a[high]          # last element as pivot
    i = low - 1
    for j in range(low, high):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]
    a[i + 1], a[high] = a[high], a[i + 1]
    return i + 1


# -------------------------------------------------------------------
# SUMMARY TABLE (for reference)
# -------------------------------------------------------------------
"""
Algorithm        Best         Average      Worst        Space     Stable
--------------------------------------------------------------------------
Bubble Sort      O(n)         O(n^2)       O(n^2)       O(1)      Yes
Selection Sort   O(n^2)       O(n^2)       O(n^2)       O(1)      No
Insertion Sort   O(n)         O(n^2)       O(n^2)       O(1)      Yes
Merge Sort       O(n log n)   O(n log n)   O(n log n)   O(n)      Yes
Quick Sort       O(n log n)   O(n log n)   O(n^2)       O(log n)  No
"""


# -------------------------------------------------------------------
# TIME ANALYSIS: benchmark on random data of increasing size
# -------------------------------------------------------------------
def benchmark():
    algorithms = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort,
    }

    sizes = [100, 500, 1000, 2000]

    print(f"{'Size':<8}", end="")
    for name in algorithms:
        print(f"{name:<18}", end="")
    print()

    for n in sizes:
        data = [random.randint(0, 100000) for _ in range(n)]
        print(f"{n:<8}", end="")
        for name, func in algorithms.items():
            arr_copy = data[:]
            start = time.perf_counter()
            func(arr_copy)
            elapsed = time.perf_counter() - start
            print(f"{elapsed:<18.6f}", end="")
        print()


if __name__ == "__main__":
    # Quick correctness check
    sample = [54, 74, 5, 13, 22, 21, 70, 7]
    print("Original:", sample)
    print("Bubble   :", bubble_sort(sample))
    print("Selection:", selection_sort(sample))
    print("Insertion:", insertion_sort(sample))
    print("Merge    :", merge_sort(sample))
    print("Quick    :", quick_sort(sample))

    print("\nBenchmark (time in seconds):\n")
    benchmark()