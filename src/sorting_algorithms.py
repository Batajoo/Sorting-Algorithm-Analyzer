import random
import time

def merge(arr, left, mid, right):
    n1 = mid - left + 1
    n2 = right - mid

    # Create temp arrays
    L = [0] * n1
    R = [0] * n2

    # Copy data to temp arrays L[] and R[]
    for i in range(n1):
        L[i] = arr[left + i]
    for j in range(n2):
        R[j] = arr[mid + 1 + j]
        
    i = 0  
    j = 0  
    k = left  

    # Merge the temp arrays back
    # into arr[left..right]
    while i < n1 and j < n2:
        if L[i] <= R[j]:
            arr[k] = L[i]
            i += 1
        else:
            arr[k] = R[j]
            j += 1
        k += 1

    # Copy the remaining elements of L[],
    # if there are any
    while i < n1:
        arr[k] = L[i]
        i += 1
        k += 1

    # Copy the remaining elements of R[], 
    # if there are any
    while j < n2:
        arr[k] = R[j]
        j += 1
        k += 1

def mergeSortAlgo(arr, left, right):
    if left < right:
        mid = (left + right) // 2

        mergeSortAlgo(arr, left, mid)
        mergeSortAlgo(arr, mid + 1, right)
        merge(arr, left, mid, right)


def mergeSortWithTimer(arr):
    start = time.perf_counter()
    mergeSortAlgo(arr, 0, len(arr) - 1)
    end = time.perf_counter()
    return (end - start) * 1000


def partition(array, low, high, pivotType="middle"):
    # Move the chosen pivot to the end, then partition around it
    if pivotType == "first":
        pivotIndex = low
    elif pivotType == "last":
        pivotIndex = high
    elif pivotType == "random":
        pivotIndex = random.randint(low, high)
    else:
        pivotIndex = (low + high) // 2
    array[pivotIndex], array[high] = array[high], array[pivotIndex]
    pivot = array[high]
    i = low - 1
    for j in range(low, high):
        if array[j] <= pivot:
            i += 1
            array[i], array[j] = array[j], array[i]
    array[i + 1], array[high] = array[high], array[i + 1]
    return i + 1


def quickSortAlgo(array, low, high, pivotType="middle"):
    # Recurse on the smaller side, loop on the larger: keeps recursion depth O(log n)
    while low < high:
        partition_index = partition(array, low, high, pivotType)
        if partition_index - low < high - partition_index:
            quickSortAlgo(array, low, partition_index - 1, pivotType)
            low = partition_index + 1
        else:
            quickSortAlgo(array, partition_index + 1, high, pivotType)
            high = partition_index - 1


def quickSortWithTimer(arr, pivotType="middle"):
    start = time.perf_counter()
    quickSortAlgo(arr, 0, len(arr) - 1, pivotType)
    end = time.perf_counter()
    return (end - start) * 1000


def bubbleSort(arr):
    n = len(arr)

    start = time.perf_counter()
    for i in range(n):
        for j in range(1, n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j+1], arr[j]
    end = time.perf_counter()

    return (end - start) * 1000


def insertionSort(arr):

    start = time.perf_counter()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key
    end = time.perf_counter()
    return (end - start) * 1000


def selectionSort(arr):
    n = len(arr)

    start = time.perf_counter()
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        temp = arr[i]
        arr[i] = arr[min_index]
        arr[min_index] = temp

    end = time.perf_counter()
    return (end - start) * 1000


def heapSort(array):
    size = len(array)

    start = time.perf_counter()
    # Build a max heap
    for index in range(size // 2 - 1, -1, -1):
        heapify(array, size, index)

    # Extract elements from the heap one by one
    for index in range(size - 1, 0, -1):
        array[0], array[index] = array[index], array[0]
        heapify(array, index, 0)

    end = time.perf_counter()
    return (end - start) * 1000


# Implementation of heapify for 0-indexed array
def heapify(array, size, index):
    largest = index

    left = 2 * index + 1
    right = 2 * index + 2

    if right < size and array[right] > array[largest]:
        largest = right

    if left < size and array[left] > array[largest]:
        largest = left

    if largest != index:
        array[index], array[largest] = array[largest], array[index]
        heapify(array, size, largest)