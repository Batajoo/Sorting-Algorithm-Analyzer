import time

def mergeSort():
    pass

def quickSort():
    pass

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