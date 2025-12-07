import string
from dataclasses import dataclass
import random
import time
import tracemalloc
from typing import List, Tuple, Dict, Callable

# ====== Dataclass for metrics ======
@dataclass
class Metrics:
    time_ms: float
    comparisons: int
    swaps_or_moves: int
    mem_kb: float
    sorted_array: List[int]


# ====== Array generators ======
MAX_VAL = 10000
MIN_VAL = -10000



def random_array(n: int) -> List[int]:
    return [random.randint(MIN_VAL, MAX_VAL) for _ in range(n)]

def random_unique_array(n: int) -> List[int]:
    return random.sample(range(MIN_VAL, MAX_VAL + n + 1), n)

def sorted_array(n: int) -> List[int]:
    return sorted(random_array(n))

def reverse_sorted_array(n: int) -> List[int]:
    return sorted(random_array(n), reverse=True)

def nearly_sorted_array(n: int, swaps: int = 5) -> List[int]:
    arr = sorted_array(n)
    for _ in range(swaps):
        i = random.randint(0, n - 1)
        j = random.randint(0, n - 1)
        arr[i], arr[j] = arr[j], arr[i]
    return arr

def many_duplicates_array(n: int, unique_vals: int = 3) -> List[int]:
    values = [random.randint(MIN_VAL, MAX_VAL) for _ in range(unique_vals)]
    return [random.choice(values) for _ in range(n)]

def constant_array(n: int, value: int = 0) -> List[int]:
    return [value] * n

def sawtooth_array(n: int, cycle: int = 5) -> List[int]:
    return [i % cycle for i in range(n)]

def negative_array(n):
    return [random.randint(MIN_VAL, -1) for _ in range(n)]

def zigzag_array(n: int) -> List[int]:
    arr = random_array(n)
    arr.sort()
    for i in range(1, n - 1, 2):
        arr[i], arr[i + 1] = arr[i + 1], arr[i]
    return arr

def patterned_array(n: int) -> List[int]:
    pattern = [1, 3, 2, 5, 4]
    return [pattern[i % len(pattern)] for i in range(n)]

# =========================
#  SINH MẢNG CHUỖI KÝ TỰ
# =========================

def random_string(length: int = 5) -> str:
    """Sinh một chuỗi ngẫu nhiên gồm chữ cái (a-z, A-Z)."""
    letters = string.ascii_letters
    return ''.join(random.choice(letters) for _ in range(length))


def random_string_array(n: int, length: int = 10) -> List[str]:
    """Sinh mảng gồm n chuỗi ngẫu nhiên, mỗi chuỗi dài length ký tự."""
    return [random_string(length) for _ in range(n)]

# ====== Utility wrapper to measure time & peak memory ======
def measure(func: Callable[[List[int]], Tuple[List[int], int, int]], arr: List[int]) -> Metrics:
    arr_copy = arr.copy()
    tracemalloc.start()
    start = time.perf_counter()
    sorted_arr, comparisons, swaps_or_moves = func(arr_copy)
    end = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    time_ms = (end - start) * 1000.0
    mem_kb = peak / 1024.0
    return Metrics(time_ms, comparisons, swaps_or_moves, mem_kb, sorted_arr)
# PHIÊN BẢN CHƯA CẢI THIỆN
def quick_sort_with_counts_old(arr: List[int]) -> Tuple[List[int], int, int]:
    comps = swaps = 0
    def iswap(a, i, j):
        nonlocal swaps
        a[i], a[j] = a[j], a[i]
        swaps += 1

    def partition_hoare(a, l, r):
        nonlocal comps
        pivot = a[(l + r) // 2]
        i, j = l, r
        while True:
            while True:
                comps += 1
                if a[i] < pivot:
                    i += 1
                    continue
                break
            while True:
                comps += 1
                if a[j] > pivot:
                    j -= 1
                    continue
                break
            if i >= j:
                return j
            iswap(a, i, j)
            i += 1
            j -= 1

    def quick_rec(a, l, r):
        if l < r:
            p = partition_hoare(a, l, r)
            quick_rec(a, l, p)
            quick_rec(a, p + 1, r)

    quick_rec(arr, 0, len(arr) - 1)
    return arr, comps, swaps


def merge_sort_with_counts_old(arr: List[int]) -> Tuple[List[int], int, int]:
    comps = moves = 0
    def merge(a, l, m, r):
        nonlocal comps, moves
        L = a[l:m+1]
        R = a[m+1:r+1]
        i = j = 0
        k = l
        while i < len(L) and j < len(R):
            comps += 1
            if L[i] <= R[j]:
                a[k] = L[i]; i += 1
            else:
                a[k] = R[j]; j += 1
            moves += 1
            k += 1
        while i < len(L):
            a[k] = L[i]; i += 1; k += 1; moves += 1
        while j < len(R):
            a[k] = R[j]; j += 1; k += 1; moves += 1

    def merge_rec(a, l, r):
        if l >= r:
            return
        m = (l + r)//2
        merge_rec(a, l, m)
        merge_rec(a, m+1, r)
        merge(a, l, m, r)

    merge_rec(arr, 0, len(arr)-1)
    return arr, comps, moves


def heap_sort_with_counts_old(arr: List[int]) -> Tuple[List[int], int, int]:
    comps = swaps = 0
    def iswap(a, i, j):
        nonlocal swaps
        a[i], a[j] = a[j], a[i]
        swaps += 1
    def sift_down(a, n, i):
        nonlocal comps, swaps
        while True:
            largest = i
            L, R = 2*i+1, 2*i+2
            if L < n:
                comps += 1
                if a[L] > a[largest]: largest = L
            if R < n:
                comps += 1
                if a[R] > a[largest]: largest = R
            if largest == i: break
            iswap(a, i, largest)
            i = largest

    n = len(arr)
    for i in range(n//2-1, -1, -1):
        sift_down(arr, n, i)
    for end in range(n-1, 0, -1):
        iswap(arr, 0, end)
        sift_down(arr, end, 0)
    return arr, comps, swaps



# PHIÊN BẢN ĐÃ CẢI THIỆN

# ====== Quick Sort with counts ======
def quick_sort_with_counts(arr: List[int]) -> Tuple[List[int], int, int]:
    comps = 0
    swaps = 0

    def iswap(a, i, j):
        nonlocal swaps
        a[i], a[j] = a[j], a[i]
        swaps += 1

    def insertion_sort_range(a, l, r):
        nonlocal comps, swaps
        for i in range(l + 1, r + 1):
            key = a[i]
            j = i - 1
            while j >= l:
                comps += 1
                if a[j] > key:
                    a[j + 1] = a[j]
                    swaps += 1
                    j -= 1
                    continue
                break
            a[j + 1] = key
            swaps += 1

    def median_of_three(a, l, r):
        nonlocal comps
        m = (l + r) // 2
        comps += 1
        if a[m] < a[l]:
            iswap(a, m, l)
        comps += 1
        if a[r] < a[l]:
            iswap(a, r, l)
        comps += 1
        if a[r] < a[m]:
            iswap(a, r, m)
        return a[(l + r) // 2]

    def partition(a, l, r):
        nonlocal comps
        pivot = median_of_three(a, l, r)
        i, j = l, r
        while True:
            while True:
                comps += 1
                if a[i] < pivot:
                    i += 1
                    continue
                break
            while True:
                comps += 1
                if a[j] > pivot:
                    j -= 1
                    continue
                break
            if i >= j:
                return j
            iswap(a, i, j)
            i += 1
            j -= 1

    def quick_rec(a, l, r):
        if l >= r:
            return
        CUTOFF = 16
        if r - l + 1 <= CUTOFF:
            insertion_sort_range(a, l, r)
            return
        p = partition(a, l, r)
        quick_rec(a, l, p)
        quick_rec(a, p + 1, r)

    quick_rec(arr, 0, len(arr) - 1)
    return arr, comps, swaps


# ====== Merge Sort with counts ======
def merge_sort_with_counts(arr: List[int]) -> Tuple[List[int], int, int]:
    comps = 0
    moves = 0

    def insertion_sort_range(a, l, r):
        nonlocal comps, moves
        for i in range(l + 1, r + 1):
            key = a[i]
            j = i - 1
            while j >= l:
                comps += 1
                if a[j] > key:
                    a[j + 1] = a[j]
                    moves += 1
                    j -= 1
                    continue
                break
            a[j + 1] = key
            moves += 1

    def merge(a, l, m, r):
        nonlocal comps, moves
        L = a[l:m + 1]
        R = a[m + 1:r + 1]
        i = j = 0
        k = l
        while i < len(L) and j < len(R):
            comps += 1
            if L[i] <= R[j]:
                a[k] = L[i]
                i += 1
            else:
                a[k] = R[j]
                j += 1
            moves += 1
            k += 1
        while i < len(L):
            a[k] = L[i]
            i += 1
            k += 1
            moves += 1
        while j < len(R):
            a[k] = R[j]
            j += 1
            k += 1
            moves += 1

    def merge_rec(a, l, r):
        CUTOFF = 16
        if r - l + 1 <= CUTOFF:
            insertion_sort_range(a, l, r)
            return
        if l >= r:
            return
        m = (l + r) // 2
        merge_rec(a, l, m)
        merge_rec(a, m + 1, r)
        if a[m] <= a[m + 1]:
            return
        merge(a, l, m, r)

    merge_rec(arr, 0, len(arr) - 1)
    return arr, comps, moves


# ====== Heap Sort with counts ======
def heap_sort_with_counts(arr: List[int]) -> Tuple[List[int], int, int]:
    comps = 0
    swaps = 0

    def iswap(a, i, j):
        nonlocal swaps
        a[i], a[j] = a[j], a[i]
        swaps += 1

    def sift_down(a, n, i):
        nonlocal comps, swaps
        while True:
            largest = i
            L = 2 * i + 1
            R = 2 * i + 2
            if L < n:
                comps += 1
                if a[L] > a[largest]:
                    largest = L
            if R < n:
                comps += 1
                if a[R] > a[largest]:
                    largest = R
            if largest == i:
                break
            iswap(a, i, largest)
            i = largest

    n = len(arr)
    if n <= 16:
        # insertion if small
        for i in range(1, n):
            key = arr[i]
            j = i - 1
            while j >= 0:
                comps += 1
                if arr[j] > key:
                    arr[j + 1] = arr[j]
                    swaps += 1
                    j -= 1
                else:
                    break
            arr[j + 1] = key
            swaps += 1
        return arr, comps, swaps

    for i in range(n // 2 - 1, -1, -1):
        sift_down(arr, n, i)
    for end in range(n - 1, 0, -1):
        iswap(arr, 0, end)
        sift_down(arr, end, 0)

    return arr, comps, swaps


# ====== Public wrappers ======
def run_quick_sort_old(arr: List[int]) -> Metrics:
    return measure(quick_sort_with_counts_old, arr)

def run_merge_sort_old(arr: List[int]) -> Metrics:
    return measure(merge_sort_with_counts_old, arr)

def run_heap_sort_old(arr: List[int]) -> Metrics:
    return measure(heap_sort_with_counts_old, arr)


def run_quick_sort(arr: List[int]) -> Metrics:
    return measure(quick_sort_with_counts, arr)

def run_merge_sort(arr: List[int]) -> Metrics:
    return measure(merge_sort_with_counts, arr)

def run_heap_sort(arr: List[int]) -> Metrics:
    return measure(heap_sort_with_counts, arr)

def run_all_algorithms(arr: List[int], order: str = "ASCENDING", mode: str = "STANDARD") -> Dict[str, Metrics]:
    if mode.upper() == "STANDARD":
        results = {
            "QuickSort": run_quick_sort_old(arr),
            "MergeSort": run_merge_sort_old(arr),
            "HeapSort": run_heap_sort_old(arr)
        }
    else:  # OPTIMIZED
        results = {
            "QuickSort": run_quick_sort(arr),
            "MergeSort": run_merge_sort(arr),
            "HeapSort": run_heap_sort(arr)
        }

    if order == "DESCENDING":
        for key in results:
            metrics = results[key]
            metrics.sorted_array = metrics.sorted_array[::-1]

    return results

