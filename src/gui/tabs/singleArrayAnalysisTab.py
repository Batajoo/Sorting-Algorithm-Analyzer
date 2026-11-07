import tkinter as tk
from tkinter import messagebox, ttk

from src.sorting_algorithms import bubbleSort, insertionSort, selectionSort, heapSort, mergeSortWithTimer, quickSortWithTimer
from src.randomArrayGenerator import generateArray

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
        self.pivotTypes = {
                    "First": tk.IntVar(),
                    "Last": tk.IntVar(),
                    "Middle": tk.IntVar(value=1),
                    "Random": tk.IntVar(),
                }
        self.create_widgets()


    def create_widgets(self):
        # Back button at the top: self.master is the notebook, and the Home tab is tab 0
        ttk.Button(self, text="← Back to Home", command=lambda: self.master.select(0)).pack(side=tk.TOP, anchor=tk.W, padx=10, pady=(10, 0))

        # Left Frame for input and buttons
        inputFrame = ttk.LabelFrame(self, text="Controls", padding=10)
        inputFrame.pack(fill=tk.Y, padx=10, pady=10, side=tk.LEFT)

        # Input options: random array of a given size, or a manually typed array
        radio_frame = ttk.LabelFrame(inputFrame, text="Input Options", padding=10)
        radio_frame.pack(fill=tk.X, padx=5, pady=5)

        self.generate_random_radio = ttk.Radiobutton(radio_frame, text="Generate Random Array", variable=self.arrayInput, value="random", command=self.toggle_input)
        self.generate_random_radio.pack(anchor=tk.W, padx=5)

        self.genearte_random_frame = ttk.Frame(radio_frame)
        self.genearte_random_frame.pack(fill=tk.X, padx=5, pady=2)
        input_size_label = ttk.Label(self.genearte_random_frame, text="Size:")
        input_size_label.pack(side=tk.LEFT, padx=(20, 5))
        self.input_size_entry = ttk.Entry(self.genearte_random_frame, textvariable=self.randomArraySize, width=10)
        self.input_size_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)

        self.manual_input_radio = ttk.Radiobutton(radio_frame, text="Manual Input (comma-separated)", variable=self.arrayInput, value="manual", command=self.toggle_input)
        self.manual_input_radio.pack(anchor=tk.W, padx=5, pady=(8, 0))
        # Hidden until "Manual Input" is selected
        self.manualArrayInput_entry = ttk.Entry(radio_frame, textvariable=self.manualArrayInput)

        # Algorithm selection in two columns
        self.algorithms_Frame = ttk.LabelFrame(inputFrame, text="Select Sorting Algorithms", padding=10)
        self.algorithms_Frame.pack(fill=tk.X, padx=5, pady=5)

        ttk.Checkbutton(self.algorithms_Frame, text="Bubble Sort", variable=self.algorthms["Bubble Sort"]["state"]).grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)
        ttk.Checkbutton(self.algorithms_Frame, text="Insertion Sort", variable=self.algorthms["Insertion Sort"]["state"]).grid(row=1, column=0, sticky=tk.W, padx=5, pady=2)
        ttk.Checkbutton(self.algorithms_Frame, text="Selection Sort", variable=self.algorthms["Selection Sort"]["state"]).grid(row=2, column=0, sticky=tk.W, padx=5, pady=2)
        ttk.Checkbutton(self.algorithms_Frame, text="Heap Sort", variable=self.algorthms["Heap Sort"]["state"]).grid(row=0, column=1, sticky=tk.W, padx=5, pady=2)
        ttk.Checkbutton(self.algorithms_Frame, text="Merge Sort", variable=self.algorthms["Merge Sort"]["state"]).grid(row=1, column=1, sticky=tk.W, padx=5, pady=2)
        ttk.Checkbutton(self.algorithms_Frame, text="Quick Sort", variable=self.algorthms["Quick Sort"]["state"], command=self.toggle_pivot_frame).grid(row=2, column=1, sticky=tk.W, padx=5, pady=2)

        # Pivot choices for quick sort: only shown while Quick Sort is checked
        self.pivotFrame = ttk.LabelFrame(inputFrame, text="Quick Sort Pivot (at least one)", padding=10)
        for column, (pivot_type, pivotVar) in enumerate(self.pivotTypes.items()):
            # pivotVar=pivotVar makes each checkbox remember its own variable
            ttk.Checkbutton(self.pivotFrame, text=pivot_type, variable=pivotVar, command=lambda pivotVar=pivotVar: self.keep_one_pivot_selected(pivotVar)).grid(row=0, column=column, sticky=tk.W, padx=5, pady=2)

        self.analyzeButton = ttk.Button(inputFrame, text="Analyze Array", command=self.analyze_array)
        self.analyzeButton.pack(fill=tk.X, padx=5, pady=(10, 2))

        # Shows which algorithm is running, e.g. "Running Bubble Sort (1/6)..."
        self.statusText = tk.StringVar(value="")
        ttk.Label(inputFrame, textvariable=self.statusText).pack(anchor=tk.W, padx=5)

        # Right Frame for results
        result_Frame = ttk.LabelFrame(self, text="Results (Sorted by Performance)", padding=10)
        result_Frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10, side=tk.LEFT)

        # Results table on the left half: one row per algorithm, fastest first
        tableFrame = ttk.Frame(result_Frame)
        tableFrame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.resultsTable = ttk.Treeview(tableFrame, columns=("algorithm", "time"), show="headings", height=8)
        self.resultsTable.heading("algorithm", text="Algorithm", anchor=tk.W)
        self.resultsTable.heading("time", text="Time (ms)", anchor=tk.W)
        self.resultsTable.column("algorithm", anchor=tk.W, width=150)
        self.resultsTable.column("time", anchor=tk.W, width=120)
        tableScrollBar = ttk.Scrollbar(tableFrame, orient=tk.VERTICAL, command=self.resultsTable.yview)
        self.resultsTable.configure(yscrollcommand=tableScrollBar.set)
        tableScrollBar.pack(side=tk.RIGHT, fill=tk.Y)
        self.resultsTable.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Sorted array preview on the right half
        previewFrame = ttk.Frame(result_Frame)
        previewFrame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)

        ttk.Label(previewFrame, text="Sorted Array (First 10):", font=("Helvetica", 13, "bold")).pack(anchor=tk.W, pady=(0, 5))
        self.sortedArrayPreview = tk.StringVar(value="")
        ttk.Entry(previewFrame, textvariable=self.sortedArrayPreview, state="readonly", font=("Helvetica", 13)).pack(fill=tk.X, ipady=6)


    def toggle_input(self):
        if self.arrayInput.get() == "random":
            self.manualArrayInput_entry.pack_forget()
            self.genearte_random_frame.pack(fill=tk.X, padx=5, pady=2, after=self.generate_random_radio)
        else:
            self.genearte_random_frame.pack_forget()
            self.manualArrayInput_entry.pack(fill=tk.X, padx=(25, 5), pady=2, after=self.manual_input_radio)

    def toggle_pivot_frame(self):
        if self.algorthms["Quick Sort"]["state"].get():
            self.pivotFrame.pack(fill=tk.X, padx=5, pady=5, after=self.algorithms_Frame)
        else:
            self.pivotFrame.pack_forget()

    def keep_one_pivot_selected(self, pivotVar):
        # If the user unchecks the last selected pivot, check it again
        selectedCount = 0
        for var in self.pivotTypes.values():
            selectedCount += var.get()
        if selectedCount == 0:
            pivotVar.set(1)

    def get_input_array(self):
        # Returns the array to sort, or None if the input is not valid
        if self.arrayInput.get() == "random":
            try:
                size = self.randomArraySize.get()
            except tk.TclError:
                size = 0
            if size <= 0:
                messagebox.showerror("Invalid Input", "Please enter a positive integer for the array size.")
                return None
            return generateArray(size, "random")

        try:
            array = [int(x) for x in self.manualArrayInput.get().split(",") if x.strip() != ""]
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid integers separated by commas.")
            return None
        if len(array) == 0:
            messagebox.showerror("Invalid Input", "Please enter at least one integer to sort.")
            return None
        return array

    def analyze_array(self):
        # Make the list of (name, sort function) to run; quick sort runs once for each checked pivot
        runList = []
        for algo_name, algo in self.algorthms.items():
            if not algo["state"].get():
                continue
            if algo_name == "Quick Sort":
                for pivot, pivotVar in self.pivotTypes.items():
                    if pivotVar.get():
                        runList.append((f"Quick Sort ({pivot})", lambda arr, p=pivot.lower(): quickSortWithTimer(arr, p)))
            else:
                runList.append((algo_name, algo["algoFunc"]))

        if len(runList) == 0:
            messagebox.showerror("No Algorithms Selected", "Please select at least one algorithm to analyze.")
            return

        array = self.get_input_array()
        if array is None:
            return

        # Clear the old results
        self.resultsTable.delete(*self.resultsTable.get_children())
        self.sortedArrayPreview.set("")

        # Run every algorithm on its own copy of the same array
        results = []
        for index, (algo_name, algoFunc) in enumerate(runList, start=1):
            self.statusText.set(f"Running {algo_name} ({index}/{len(runList)})...")
            self.update_idletasks()  # redraw the window so the status text shows before the sort starts
            timeMs = algoFunc(list(array))
            results.append((algo_name, timeMs))

        # Fastest algorithm first
        results.sort(key=lambda result: result[1])
        for algo_name, timeMs in results:
            self.resultsTable.insert("", tk.END, values=(algo_name, f"{timeMs:.7f}"))

        # Show the first 10 numbers of the sorted array
        sortedArray = sorted(array)
        preview = ", ".join(str(number) for number in sortedArray[:10])
        if len(sortedArray) > 10:
            preview += ", ..."
        self.sortedArrayPreview.set(preview)

        self.statusText.set("Done.")
