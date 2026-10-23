import tkinter as tk
from tkinter import messagebox, ttk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from src.graph import plot_graph
from src.sorting_algorithms import bubbleSort, insertionSort, selectionSort, heapSort
from src.randomArrayGenerator import randomArrayGenerator


class AnalyzeTab(ttk.Frame):
    DEFAULT_INPUT_SIZES = [10, 50, 70, 100, 250, 500, 750, 1000, 2000, 3000, 4000]

    def __init__(self, parent):
        super().__init__(parent)
        self.algorthms = {
            "Bubble Sort": bubbleSort,
            "Insertion Sort": insertionSort,
            "Selection Sort": selectionSort,
            "Heap Sort": heapSort,
        }

        self.create_widgets()


    def create_widgets(self):
        controls = ttk.LabelFrame(self, text="Benchmark Controls", padding=10)
        controls.pack(fill=tk.X, padx=10, pady=10)

        ttk.Label(controls, text="Input Sizes (comma-separated):").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        self.input_size_entry = ttk.Entry(controls)
        self.input_size_entry.grid(row=0, column=1, sticky=tk.W, padx=5, pady=5)
        self.input_size_entry.insert(0, ','.join(map(str, AnalyzeTab.DEFAULT_INPUT_SIZES)))       

        ttk.Button(controls, text="Run Benchmark", command=self.run_benchmark).grid(row=0, column=2, sticky=tk.W, padx=5, pady=5)

        # Graph Area
        graph_frame = ttk.Frame(self)
        graph_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.fig = Figure(figsize=(6, 4))
        self.canvas = FigureCanvasTkAgg(self.fig, master=graph_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


    def run_benchmark(self):
        try: 
            sizeList = [int(x) for x in self.input_size_entry.get().split(',')]
            sizeList.sort()

            timesList = []
            for algo_name in list(self.algorthms):
                algo_func = self.algorthms[algo_name]
                timesList.append([algo_func(randomArrayGenerator(n)) for n in sizeList])

            algoNameList = list(self.algorthms.keys())
            plot_graph(self.fig, self.canvas, algoNameList, sizeList, timesList)

        except ValueError:
                messagebox.showerror("Invalid Input", "Please enter valid integers separated by commas.")
                return



