from operator import ge
import tkinter as tk
from tkinter import messagebox, ttk

from src.sorting_algorithms import bubbleSort, insertionSort, selectionSort, heapSort, mergeSortWithTimer, quickSortWithTimer

class SingleArrayAnalysisTab(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.randomArraySize = tk.IntVar(value=10)
        self.arrayInput = tk.StringVar(value="random")
        self.manualArrayInput = tk.StringVar(value="")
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
                    "Merge Sort": {
                         "algoFunc":mergeSortWithTimer,
                         "state": tk.IntVar()},
                    "Quick Sort": {
                         "algoFunc":quickSortWithTimer,
                         "state": tk.IntVar()},
                }
        self.create_widgets()


    def create_widgets(self):
        # Left Frame for input and buttons 
        inputFrame = ttk.Frame(self, padding= 10)
        inputFrame.pack(fill=tk.X, padx=10, pady=10, side=tk.LEFT)

        label_font = ("Helvetica", 14, "bold")
        ttk.Label(inputFrame, text="Input Options", font=label_font).pack(anchor=tk.W, pady=5)

        radio_frame = ttk.Frame(inputFrame)
        radio_frame.pack(fill=tk.X, padx=10, pady=5)

        genearte_random_frame = ttk.Frame(radio_frame)
        genearte_random_frame.pack(fill=tk.X, padx=5)
        generate_random_radio = ttk.Radiobutton(genearte_random_frame, text="Generate Random Array", variable=self.arrayInput, value="random", command=lambda: self.toggle_input(self.input_size_entry))
        generate_random_radio.pack(padx=5, fill=tk.X)

        input_size_label = ttk.Label(genearte_random_frame, text="Size:")
        input_size_label.pack(side=tk.LEFT, padx=5)
        self.input_size_entry = ttk.Entry(genearte_random_frame, textvariable=self.randomArraySize)
        self.input_size_entry.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)

        manual_input_radio = ttk.Radiobutton(radio_frame, text="Manual Input", variable=self.arrayInput, value="manual", command=lambda: self.toggle_input(self.manualArrayInput_entry))
        manual_input_radio.pack(padx=5, fill=tk.X)
        self.manualArrayInput_entry = ttk.Entry(radio_frame, textvariable=self.manualArrayInput)
        self.manualArrayInput_entry.pack(padx=5, fill=tk.X)

        self.manualArrayInput_entry.pack_forget()

        result_Frame = ttk.Frame(self, padding=10)
        result_Frame.pack(fill=tk.X, padx=10, pady=10, side=tk.RIGHT)

        algorithms_Frame = ttk.Frame(inputFrame, padding=10)
        algorithms_Frame.pack(fill=tk.X, padx=10, pady=5)

        ttk.Label(algorithms_Frame, text="Select Sorting Algorithms", font=label_font).pack(anchor=tk.W, pady=5)

        algorithms_grid = ttk.Frame(algorithms_Frame)
        algorithms_grid.pack(fill=tk.X, padx=5, pady=5)

        ttk.Checkbutton(algorithms_grid, text="Bubble Sort", variable=self.algorthms["Bubble Sort"]["state"]).grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)
        ttk.Checkbutton(algorithms_grid, text="Insertion Sort", variable=self.algorthms["Insertion Sort"]["state"]).grid(row=1, column=0, sticky=tk.W, padx=5, pady=2)
        ttk.Checkbutton(algorithms_grid, text="Selection Sort", variable=self.algorthms["Selection Sort"]["state"]).grid(row=2, column=0, sticky=tk.W, padx=5, pady=2)
        ttk.Checkbutton(algorithms_grid, text="Heap Sort", variable=self.algorthms["Heap Sort"]["state"]).grid(row=0, column=1, sticky=tk.W, padx=5, pady=2)
        ttk.Checkbutton(algorithms_grid, text="Merge Sort", variable=self.algorthms["Merge Sort"]["state"]).grid(row=1, column=1, sticky=tk.W, padx=5, pady=2)
        ttk.Checkbutton(algorithms_grid, text="Quick Sort", variable=self.algorthms["Quick Sort"]["state"]).grid(row=2, column=1, sticky=tk.W, padx=5, pady=2)

        ttk.Button(algorithms_Frame, text="Analyze Array").pack(pady=10, fill=tk.X, padx=5)

        

    def toggle_input(self, entry_widget):
        if self.arrayInput.get() == "random":
            entry_widget.pack(fill=tk.X, padx=5)
            self.manualArrayInput_entry.pack_forget()
        elif self.arrayInput.get() == "manual":
            entry_widget.pack(fill=tk.X, padx=5)
            self.input_size_entry.pack_forget()

   