import sys
import time

sys.setrecursionlimit(10000)   
#iterative factorial
def factorial_iterative(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
# 2. RECURSIVE FACTORIAL
        
def factorial_recursive(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)



# TIME ANALYSIS: benchmark for increasing n
def benchmark():
    values = [100, 500, 1000, 3000, 5000]

    print(f"{'n':<8}{'Iterative (s)':<18}{'Recursive (s)':<18}")
    for n in values:
        start = time.perf_counter()
        factorial_iterative(n)
        t_iter = time.perf_counter() - start

        start = time.perf_counter()
        factorial_recursive(n)
        t_rec = time.perf_counter() - start

        print(f"{n:<8}{t_iter:<18.6f}{t_rec:<18.6f}")


if __name__ == "__main__":
    
    n = 10
    print(f"{n}! (iterative) = {factorial_iterative(n)}")
    print(f"{n}! (recursive) = {factorial_recursive(n)}")

    print("\nBenchmark (time in seconds):\n")
    benchmark()