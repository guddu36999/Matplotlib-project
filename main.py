import random
import time
import matplotlib.pyplot as plt


def bubble_sort(arr):
    for i in range(len(arr)):
        for j in range(0, len(arr)-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr)//2
        L = arr[:mid]
        R = arr[mid:]
        merge_sort(L)
        merge_sort(R)
        i = j = k = 0
        while i < len(L) and j < len(R):
            arr[k] = L[i] if L[i] < R[j] else R[j]
            if L[i] < R[j]: i += 1
            else: j += 1
            k += 1
        while i < len(L):
            arr[k] = L[i]; i += 1; k += 1
        while j < len(R):
            arr[k] = R[j]; j += 1; k += 1

def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr)//2]
    left = [x for x in arr if x < pivot]
    mid  = [x for x in arr if x == pivot]
    right= [x for x in arr if x > pivot]
    return quick_sort(left) + mid + quick_sort(right)

def heapify(arr, n, i):
    largest = i
    l = 2*i+1
    r = 2*i+2
    if l < n and arr[l] > arr[largest]: largest = l
    if r < n and arr[r] > arr[largest]: largest = r
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

def heap_sort(arr):
    n = len(arr)
    for i in range(n//2 - 1, -1, -1):
        heapify(arr, n, i)
    for i in range(n-1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        heapify(arr, i, 0)


algorithms = {
    "bubble": bubble_sort,
    "insertion": insertion_sort,
    "merge": merge_sort,
    "quick": quick_sort,
    "heap": heap_sort
}


algo_name = input("Enter sorting algorithm (bubble/insertion/merge/quick/heap): ").lower()

if algo_name not in algorithms:
    print("Invalid algorithm name!")
else:
    sort_func = algorithms[algo_name]
    input_sizes = [100, 200, 400, 800, 1600]
    times = []

    for n in input_sizes:
        base = [random.randint(0, 10000) for _ in range(n)]
        arr = base.copy()
        start = time.time()
        if algo_name == "quick":
            sort_func(arr)
        else:
            sort_func(arr)
        end = time.time()
        times.append(end - start)

   
    plt.plot(input_sizes, times, marker='o')
    plt.title(f"Time Complexity of {algo_name.capitalize()} Sort")
    plt.xlabel("Input Size")
    plt.ylabel("Time (seconds)")
    plt.grid(True)
    plt.show()