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
            "Bubble Sort": {
                 "algoFunc":bubbleSort,
                 "state": tk.IntVar()},
            "Insertion Sort": {
                 "algoFunc":insertionSort,
                 "state": tk.IntVar()},
            "Selection Sort": {
                 "algoFunc":selectionSort,
                 "state": tk.IntVar()},
            "Heap Sort": {
                 "algoFunc":heapSort,
                 "state": tk.IntVar()},
        }
        self.scrollBarStatus = tk.IntVar()
        self.create_widgets()


    def create_widgets(self):
        controls = ttk.LabelFrame(self, text="Benchmark Controls", padding=10)
        controls.pack(fill=tk.X, padx=10, pady=10)

        ttk.Label(controls, text="Input Sizes (comma-separated):").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        self.input_size_entry = ttk.Entry(controls)
        self.input_size_entry.grid(row=0, column=1, sticky=tk.W, padx=5, pady=5)
        self.input_size_entry.insert(0, ','.join(map(str, AnalyzeTab.DEFAULT_INPUT_SIZES)))       

        ttk.Button(controls, text="Run Benchmark", command=self.run_benchmark).grid(row=0, column=2, sticky=tk.W, padx=5, pady=5)


        self.bubbleSortCheckButton = ttk.Checkbutton(controls, text="Bubble Sort", variable=self.algorthms["Bubble Sort"]["state"], onvalue=1, offvalue=0)
        self.insertionSortCheckButton = ttk.Checkbutton(controls, text="Insertion Sort", variable=self.algorthms["Insertion Sort"]["state"], onvalue=1, offvalue=0)
        self.heapSortCheckButton = ttk.Checkbutton(controls, text="Heap Sort", variable=self.algorthms["Heap Sort"]["state"], onvalue=1, offvalue=0)
        self.selectionSortCheckButton = ttk.Checkbutton(controls, text="Selection Sort", variable=self.algorthms["Selection Sort"]["state"], onvalue=1, offvalue=0)

        #required button laytouting
        self.bubbleSortCheckButton.grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.insertionSortCheckButton.grid(row=1, column=1, sticky=tk.W, padx=5, pady=5)
        self.selectionSortCheckButton.grid(row=1, column=2, sticky=tk.W, padx=5, pady=5)
        self.heapSortCheckButton.grid(row=1, column=3, sticky=tk.W, padx=5, pady=5)

        graphOptions = ttk.LabelFrame(controls, text="Graph Options", padding=10)
        graphOptions.grid(row=2, column=0, columnspan=4, sticky=tk.EW, padx=5, pady=5)
        self.showIndividualGraphsCheckButton = ttk.Checkbutton(graphOptions, text="Show Individual Graphs", variable=self.scrollBarStatus, onvalue=1, offvalue=0)
        self.showIndividualGraphsCheckButton.pack(fill=tk.X, padx=5, pady=5)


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

            timesList, algoNameList = [], []
            for algo_name, algo in self.algorthms.items():
                if not algo["state"].get():
                    continue
                algoNameList.append(algo_name)
                timesList.append([algo["algoFunc"](randomArrayGenerator(n)) for n in sizeList])

            plot_graph(self.fig, self.canvas, algoNameList, sizeList, timesList)

        except ValueError:
                messagebox.showerror("Invalid Input", "Please enter valid integers separated by commas.")
                return



