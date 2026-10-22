import matplotlib.pyplot as plt
from src.randomArrayGenerator import randomArrayGenerator
from src.sorting_algorithms import bubbleSort

def plot_graph():
    x = [10, 50, 70, 100, 250, 500, 750, 1000, 2000, 4000]
    y = [bubbleSort(randomArrayGenerator(n)) for n in x]
    plt.figure(figsize=(8,6))
    plt.plot(x, y)
    plt.xlabel('input size (n)')
    plt.ylabel('time taken (ms)')
    plt.legend()
    plt.show()
    print(y)