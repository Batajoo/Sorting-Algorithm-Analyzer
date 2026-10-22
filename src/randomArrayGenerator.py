import random

def randomArrayGenerator(n):
    arr = []
    for _ in range(n):
        arr.append(random.randint(1, n))

    return arr