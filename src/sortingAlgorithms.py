import time

def merge(arrayA, arrayB):
    # creating new array to store the merged values
    arrayC = []

    # using indexed based approach to merge the two array as using the same array requires removing the first element 
    #  and removing the first element has a time complexity of O(n)
    indexA, indexB = 0, 0

    # merging two array by comparing the smaller element from each array
    while indexA < len(arrayA) and indexB < len(arrayB):
        if arrayA[indexA] > arrayB[indexB]:
            arrayC.append(arrayB[indexB])
            indexB += 1
        else:
            arrayC.append(arrayA[indexA])
            indexA += 1

    # checking if there is any element in arrayA if yes, then add it to arrayC  
    while indexA < len(arrayA):
        arrayC.append(arrayA[indexA])
        indexA += 1

    # checking if there is any element in arrayB if yes, then add it to arrayC
    while indexB < len(arrayB):
        arrayC.append(arrayB[indexB])
        indexB += 1

    return arrayC


def mergeSortAlgo(arr):
    # base case where if array is smaller than or equal to 1 it return the array as it does not need sorting
    if len(arr) <= 1:
        return arr

    # dividing the array into two halves and each half is a new copy 
    mid = len(arr) // 2
    left = mergeSortAlgo(arr[:mid])
    right = mergeSortAlgo(arr[mid:])

    # merging the two sorted halves back together
    return merge(left, right)


# Merge sort with timer
def mergeSortWithTimer(arr):
    start = time.perf_counter()
    # copies the sorted array back to the original array
    arr[:] = mergeSortAlgo(arr)
    end = time.perf_counter()
    return (end - start) * 1000



def partition(array, low, high):
    pivot = array[high]
    i = low - 1
    for j in range(low, high):
        if array[j] < pivot:
            i += 1
            temp = array[i]
            array[i] = array[j]
            array[j] = temp

    temp = array[i + 1]
    array[i + 1] = array[high]
    array[high] = temp

    return i + 1


# Quick sort (normal) - last element as the pivot
def quickSortLastPivotAlgo(array, low, high):
    # loops instead of making a second recursive call so sorted input does not hit the recursion limit
    while low < high:
        # partitions and returns the partition index
        partition_index = partition(array, low, high)

        # using this approach because it limits the recursion depth to the smaller partition side otherwise it will show recurision depth error
        # recursively sorts the smaller side, then keeps looping on the larger side
        if partition_index - low < high - partition_index:
            quickSortLastPivotAlgo(array, low, partition_index - 1)
            low = partition_index + 1
        else:
            quickSortLastPivotAlgo(array, partition_index + 1, high)
            high = partition_index - 1


# Quick sort (normal) with timer
def quickSortLastPivotWithTimer(arr):
    start = time.perf_counter()
    quickSortLastPivotAlgo(arr, 0, len(arr) - 1)
    end = time.perf_counter()
    return (end - start) * 1000


# function returns the median of three elements in the array low, middle, and high
def medianOfThreeIndex(array, low, high):
    mid = (low + high) // 2
    first, middle, last = array[low], array[mid], array[high]
    if (first <= middle <= last):
        return mid
    elif (last <= middle <= first):
        return mid
    elif (middle <= first <= last):
        return low
    elif (last <= first <= middle):
        return low
    else:
        return high


# Quick sort (median of three) : the median of low, middle and high as the pivot for each recursive call
def quickSortMedianOfThreeAlgo(array, low, high):
    # loops instead of making a second recursive call so large inputs do not hit the recursion limit
    while low < high:
        # finds the median index of low, middle, and high, and swaps median with high
        median_index = medianOfThreeIndex(array, low, high)
        temp = array[median_index]
        array[median_index] = array[high]
        array[high] = temp
        # partitions and returns the partition index
        partition_index = partition(array, low, high)

        # using this approach because it limits the recursion depth to the smaller partition side otherwise it will show recurision depth error
        # recursively sorts the smaller side, then keeps looping on the larger side
        if partition_index - low < high - partition_index:
            quickSortMedianOfThreeAlgo(array, low, partition_index - 1)
            low = partition_index + 1
        else:
            quickSortMedianOfThreeAlgo(array, partition_index + 1, high)
            high = partition_index - 1


# Quick sort (median of three) with timer
def quickSortMedianOfThreeWithTimer(arr):
    start = time.perf_counter()
    quickSortMedianOfThreeAlgo(arr, 0, len(arr) - 1)
    end = time.perf_counter()
    return (end - start) * 1000


# Bubble sort with timer
def bubbleSort(arr):
    n = len(arr)
    # start time recorded
    start = time.perf_counter()

    # this loop runs the loop for n time so that it does n passes to short the array
    for i in range(n):
        # this loop makes the swap for each passes and puts the largest element at the last when it finishes it
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j+1], arr[j]

    # end time recorded 
    end = time.perf_counter()

    # return time recorded in milliseconds
    return (end - start) * 1000


# Insertion sort with timer
def insertionSort(arr):
    # Start time recorded
    start = time.perf_counter()

    # The loop start from index 1 as we need to compare and insert the current index i to the 
    #   left side or the array. Also, the left side of the index i will be sorted after each iteration
    for index in range(1, len(arr)):
        key = arr[index]
        j = index - 1

        # Finding the current position of key in the left part of array from index i
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1

        # placing the key in correct position to satisfying sorted order
        arr[j + 1] = key

    # end time recorded
    end = time.perf_counter()

    # returns the runtime in milliseconds
    return (end - start) * 1000


# Selection sort with timer
def selectionSort(arr):
    n = len(arr)

    # start time recorded
    start = time.perf_counter()

    # iterates over n time so it each time it find the min_index and swaps it with the current index 
    for index in range(0, n):
        min_index = index

        # finds the minimum index to the right of the array and swaps it with the current index
        for j in range(index + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # swaps the current index and min_index
        temp = arr[index]
        arr[index] = arr[min_index]
        arr[min_index] = temp

    # end time recorded
    end = time.perf_counter()

    #return the time duration in milliseconds
    return (end - start) * 1000


# Heap sort with timer
def heapSort(array):
    n = len(array)

    start = time.perf_counter()
    # Build a max heap by passing the array
    buildHeap(array)

    # Using for loop to take first element of the heap and replacing to last part of the array
    for index in range(n - 1, 0, -1):
        temp = array[index]
        array[index] = array[0]
        array[0] = temp

        heapify(array, index, 0)

    end = time.perf_counter()
    return (end - start) * 1000


# build heap 
def buildHeap(array):
    n = len(array)
    halfIndex = (n // 2) - 1
    
    for index in range(halfIndex, -1, -1):
        heapify(array, n, index)


# Implementation of heapify for 0-indexed array
def heapify(array, n, index):

    left = 2* index + 1
    right = 2 * index + 2
    maxIndex = index

    if left < n and array[left] > array[index]:
        maxIndex = left

    else:
        maxIndex = index

    if right < n and array[right] > array[maxIndex]:
        maxIndex = right

    if maxIndex != index:
        temp = array[index]
        array[index] = array[maxIndex]
        array[maxIndex] = temp

        heapify(array, n, maxIndex)
    