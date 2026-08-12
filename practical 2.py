import random
import time


# -------------------------------------------------------------------
# 1. LINEAR SEARCH
# -------------------------------------------------------------------
# Idea: check every element one by one until the target is found or
# the list ends. Works on both sorted and unsorted data.
# Time Complexity:
#   Best  : O(1)   -> target is the first element
#   Avg   : O(n)
#   Worst : O(n)   -> target is last element or not present
# Space Complexity: O(1)
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


# -------------------------------------------------------------------
# 2. BINARY SEARCH (Iterative)
# -------------------------------------------------------------------
# Idea: requires a SORTED list. Repeatedly compare the target to the
# middle element and eliminate half the search space each time.
# Time Complexity:
#   Best  : O(1)         -> target is the middle element
#   Avg   : O(log n)
#   Worst : O(log n)
# Space Complexity: O(1)
def binary_search_iterative(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# -------------------------------------------------------------------
# 3. BINARY SEARCH (Recursive)
# -------------------------------------------------------------------
# Same logic as above, expressed recursively.
# Time Complexity : O(log n) average/worst, O(1) best
# Space Complexity: O(log n)  -> recursion call stack
def binary_search_recursive(arr, target, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1

    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, high)
    else:
        return binary_search_recursive(arr, target, low, mid - 1)


# -------------------------------------------------------------------
# SUMMARY TABLE (for reference)
# -------------------------------------------------------------------
"""
Algorithm            Best     Average     Worst       Space      Requires Sorted?
-----------------------------------------------------------------------------------
Linear Search         O(1)     O(n)        O(n)        O(1)       No
Binary Search (iter)  O(1)     O(log n)    O(log n)    O(1)       Yes
Binary Search (rec)   O(1)     O(log n)    O(log n)    O(log n)   Yes
"""


# -------------------------------------------------------------------
# TIME ANALYSIS: benchmark on sorted data of increasing size
# -------------------------------------------------------------------
def benchmark():
    sizes = [1000, 10000, 100000, 1000000]

    print(f"{'Size':<10}{'Linear Search':<18}{'Binary (iter)':<18}{'Binary (rec)':<18}")

    for n in sizes:
        data = list(range(n))          # sorted list 0..n-1
        target = -1                     # worst case: not present, forces full scan

        start = time.perf_counter()
        linear_search(data, target)
        t_linear = time.perf_counter() - start

        start = time.perf_counter()
        binary_search_iterative(data, target)
        t_bin_iter = time.perf_counter() - start

        start = time.perf_counter()
        binary_search_recursive(data, target)
        t_bin_rec = time.perf_counter() - start

        print(f"{n:<10}{t_linear:<18.6f}{t_bin_iter:<18.6f}{t_bin_rec:<18.6f}")


if __name__ == "__main__":
    # Quick correctness check
    sample = [5, 7, 13, 17, 29, 38, 41, 55, 67, 88]
    print("Sorted list:", sample)
    print("Linear search for 41 :", linear_search(sample, 41))
    print("Binary search (iter) for 41:", binary_search_iterative(sample, 41))
    print("Binary search (rec)  for 41:", binary_search_recursive(sample, 41))
    print("Search for missing value 99:", binary_search_iterative(sample, 99))

    print("\nBenchmark (worst case, time in seconds):\n")
    benchmark()