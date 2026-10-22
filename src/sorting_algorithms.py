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

def insertionSort():
    pass

def selectionSort():
    pass

def heapSort():
    pass