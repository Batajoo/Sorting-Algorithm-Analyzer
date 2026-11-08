import random

def randomArrayGenerator(n):
    arr = []
    for _ in range(n):
        arr.append(random.randint(1, n))

    return arr

def generateArray(n, arrayType):
    arr = randomArrayGenerator(n)
    if arrayType == "sorted":
        arr.sort()
    elif arrayType == "reversed":
        arr.sort(reverse=True)

    return arr