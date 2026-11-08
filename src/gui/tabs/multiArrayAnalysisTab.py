import csv
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure

from src.gui.graph import plot_graph
from src.sortingAlgorithms import bubbleSort, insertionSort, selectionSort, heapSort, mergeSortWithTimer
from src.sortingAlgorithms import quickSortLastPivotWithTimer, quickSortMedianOfThreeWithTimer
from src.inputArrayGenerator import generateArray


class MultiArrayAnalysisTab(ttk.Frame):
    DEFAULT_INPUT_SIZES = [0,100,150,300,450,600,800,1000,1200,1500,1800,2100,2500,3000,3500,4000,4500,5000,6000,7000,8000,9000,10000]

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
            "Merge Sort": {
                 "algoFunc":mergeSortWithTimer,
                 "state": tk.IntVar()},
            "Quick Sort": {
                 "algoFunc":None,  # quick sort runs one function per checked pivot, see self.quickSortFunctions
                 "state": tk.IntVar()},
        }
        self.scrollBarStatus = tk.IntVar()
        self.individualCanvasGraphsList = []
        self.graphWindowList = []
        self.arrayType = tk.StringVar(value="random")
        self.lastResults = None  # (sizeList, algoNameList, timesList) from the latest benchmark
        self.pivotTypes = {
            "Regular (Last)": tk.IntVar(),
            "Median of Three": tk.IntVar(value=1),
        }
        # The quick sort function to run for each pivot type
        self.quickSortFunctions = {
            "Regular (Last)": quickSortLastPivotWithTimer,
            "Median of Three": quickSortMedianOfThreeWithTimer,
        }
        self.create_widgets()


    def create_widgets(self):
        # The macOS theme ignores border settings, so borrow clam's border element for a visible box style
        style = ttk.Style()
        if "Card.border" not in style.element_names():
            style.element_create("Card.border", "from", "clam", "Labelframe.border")
        style.layout("Card.TLabelframe", [("Card.border", {"sticky": "nswe"})])
        style.configure("Card.TLabelframe", bordercolor="#7a7a7a", lightcolor="#7a7a7a", darkcolor="#7a7a7a", relief="solid", borderwidth=1)

        # Back button at the top: self.master is the notebook, and the Home tab is tab 0
        ttk.Button(self, text="← Back to Home", command=lambda: self.master.select(0)).pack(anchor=tk.W, padx=10, pady=(10, 0))

        controls = ttk.LabelFrame(self, text="Benchmark Controls", padding=10, style="Card.TLabelframe")
        controls.pack(fill=tk.X, padx=10, pady=10)

        inputRow = ttk.Frame(controls)
        inputRow.grid(row=0, column=0, columnspan=6, sticky=tk.W)
        ttk.Label(inputRow, text="Input Sizes (comma-separated):").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        self.input_size_entry = ttk.Entry(inputRow, width=60)
        self.input_size_entry.grid(row=0, column=1, sticky=tk.W, padx=5, pady=5)
        self.input_size_entry.insert(0, ','.join(map(str, MultiArrayAnalysisTab.DEFAULT_INPUT_SIZES)))  

        selectAlgorithmsRow = ttk.LabelFrame(controls, text="Select Algorithms", padding=10, style="Card.TLabelframe")
        selectAlgorithmsRow.grid(row=1, column=0, columnspan=6, sticky=tk.W)

        # Right side of the controls: array type and graph options stacked
        rightOptions = ttk.Frame(controls)
        rightOptions.grid(row=0, column=6, rowspan=4, sticky=tk.NE, padx=5)
        controls.columnconfigure(6, weight=1)

        arrayTypeLabelFrame = ttk.LabelFrame(rightOptions, text="Array Type", padding=10, style="Card.TLabelframe")
        arrayTypeLabelFrame.pack(fill=tk.X, padx=5, pady=5)
        self.randomArrayRadioButton = ttk.Radiobutton(arrayTypeLabelFrame, text="Random", variable=self.arrayType, value="random")
        self.sortedArrayRadioButton = ttk.Radiobutton(arrayTypeLabelFrame, text="Sorted", variable=self.arrayType, value="sorted")
        self.reversedArrayRadioButton = ttk.Radiobutton(arrayTypeLabelFrame, text="Reversed", variable=self.arrayType, value="reversed")
        self.randomArrayRadioButton.grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
        self.sortedArrayRadioButton.grid(row=0, column=1, sticky=tk.W, padx=5, pady=5)
        self.reversedArrayRadioButton.grid(row=0, column=2, sticky=tk.W, padx=5, pady=5)
        

        self.bubbleSortCheckButton = ttk.Checkbutton(selectAlgorithmsRow, text="Bubble Sort", variable=self.algorthms["Bubble Sort"]["state"], onvalue=1, offvalue=0)
        self.insertionSortCheckButton = ttk.Checkbutton(selectAlgorithmsRow, text="Insertion Sort", variable=self.algorthms["Insertion Sort"]["state"], onvalue=1, offvalue=0)
        self.heapSortCheckButton = ttk.Checkbutton(selectAlgorithmsRow, text="Heap Sort", variable=self.algorthms["Heap Sort"]["state"], onvalue=1, offvalue=0)
        self.selectionSortCheckButton = ttk.Checkbutton(selectAlgorithmsRow, text="Selection Sort", variable=self.algorthms["Selection Sort"]["state"], onvalue=1, offvalue=0)
        self.mergeSortCheckButton = ttk.Checkbutton(selectAlgorithmsRow, text="Merge Sort", variable=self.algorthms["Merge Sort"]["state"], onvalue=1, offvalue=0)
        self.quickSortCheckButton = ttk.Checkbutton(selectAlgorithmsRow, text="Quick Sort", variable=self.algorthms["Quick Sort"]["state"], onvalue=1, offvalue=0, command=self.toggle_pivot_frame)
        #required button laytouting
        self.bubbleSortCheckButton.grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.insertionSortCheckButton.grid(row=1, column=1, sticky=tk.W, padx=5, pady=5)
        self.selectionSortCheckButton.grid(row=1, column=2, sticky=tk.W, padx=5, pady=5)
        self.heapSortCheckButton.grid(row=1, column=3, sticky=tk.W, padx=5, pady=5)
        self.mergeSortCheckButton.grid(row=1, column=4, sticky=tk.W, padx=5, pady=5)
        self.quickSortCheckButton.grid(row=1, column=5, sticky=tk.W, padx=5, pady=5)

        # Pivot choices for quick sort: only visible while Quick Sort is checked
        self.pivotFrame = ttk.LabelFrame(controls, text="Quick Sort Pivot", padding=10, style="Card.TLabelframe")
        self.pivotFrame.grid(row=2, column=0, columnspan=6, sticky=tk.W, padx=5, pady=5)
        for column, (pivotName, pivotVar) in enumerate(self.pivotTypes.items()):
            ttk.Checkbutton(self.pivotFrame, text=pivotName, variable=pivotVar, onvalue=1, offvalue=0).grid(row=0, column=column, sticky=tk.W, padx=5, pady=5)
        self.pivotFrame.grid_remove()

        graphOptions = ttk.LabelFrame(rightOptions, text="Graph Options", padding=10, style="Card.TLabelframe")
        graphOptions.pack(fill=tk.X, padx=5, pady=5)
        self.showIndividualGraphsCheckButton = ttk.Checkbutton(graphOptions, text="Show Individual Graphs", variable=self.scrollBarStatus, onvalue=1, offvalue=0)
        self.showIndividualGraphsCheckButton.pack(fill=tk.X, padx=5, pady=5)
        ttk.Button(graphOptions, text="Export Table (CSV)", command=self.export_results).pack(fill=tk.X, padx=5, pady=5)

        ttk.Button(controls, text="Start Benchmark", command=self.run_benchmark).grid(row=3, column=0, columnspan=6, pady=(10, 2))

        # Shows "Running..." while sorting and "Done." when finished
        self.statusText = tk.StringVar(value="")
        ttk.Label(controls, textvariable=self.statusText).grid(row=4, column=0, columnspan=6)
        
        
        # Graph Area

        graphArea = ttk.Frame(self)
        graphArea.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        #Left graph: This is the main comparison graph (not scrollable)
        leftFrame = ttk.LabelFrame(graphArea, text="Main Comparison Graph", padding=10, style="Card.TLabelframe")
        leftFrame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.fig = Figure(figsize=(6, 4))
        self.canvas = FigureCanvasTkAgg(self.fig, master=leftFrame)
        NavigationToolbar2Tk(self.canvas, leftFrame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        #Right graph ScrollBar: This is the individual graphs (scrollable)
        rightFrame = ttk.LabelFrame(graphArea, text="Individual Graphs", padding=10, style="Card.TLabelframe")
        rightFrame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.graphCanvas = tk.Canvas(rightFrame, yscrollincrement=3)
        self.individualGraphsScrollBar = ttk.Scrollbar(rightFrame, orient=tk.VERTICAL, command=self.graphCanvas.yview)
        self.graphCanvas.configure(yscrollcommand=self.individualGraphsScrollBar.set)

        self.individualGraphsScrollBar.pack(side=tk.RIGHT, fill=tk.Y)
        self.graphCanvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        

        self.graphFrame = ttk.Frame(self.graphCanvas)
        frameWindow = self.graphCanvas.create_window((0, 0), window=self.graphFrame, anchor="nw")
        self.graphFrame.bind("<Configure>", lambda event: self.graphCanvas.configure(scrollregion=self.graphCanvas.bbox("all")))
        self.graphCanvas.bind("<Configure>", lambda event: self.graphCanvas.itemconfigure(frameWindow, width=event.width))
        

    def toggle_pivot_frame(self):
        if self.algorthms["Quick Sort"]["state"].get():
            self.pivotFrame.grid()
        else:
            self.pivotFrame.grid_remove()

    def clear_individual_graphs(self):
        for widget in self.graphFrame.winfo_children():
            widget.destroy()
        

        
    def run_benchmark(self):
        try:
            try: 
                sizeList = [int(x) for x in self.input_size_entry.get().split(',')]
                sizeList.sort()
    
            except ValueError:
                    messagebox.showerror("Invalid Input", "Please enter valid integers separated by commas.")
                    return

            # Remove individual graphs from previous runs
            self.clear_individual_graphs()
            
            # Run selected algorithms

            # Build the list of (name, sort function) to run; quick sort gets one entry per checked pivot
            runList = []
            for algo_name, algo in self.algorthms.items():
                if not algo["state"].get():
                    continue
                if algo_name == "Quick Sort":
                    selectedPivots = [pivot for pivot, var in self.pivotTypes.items() if var.get()]
                    if not selectedPivots:
                        messagebox.showerror("No Pivot Selected", "Please select at least one pivot type for Quick Sort.")
                        return
                    for pivot in selectedPivots:
                        runList.append((f"Quick Sort - {pivot}", self.quickSortFunctions[pivot]))
                else:
                    runList.append((algo_name, algo["algoFunc"]))

            self.statusText.set("Running...")
            self.update_idletasks()  # redraw the window so the status text shows before sorting starts
            timesList, algoNameList = [], []
            for algo_name, algoFunc in runList:
                algoNameList.append(algo_name)

                algoTimes = []
                for n in sizeList:
                    times = algoFunc(generateArray(n, self.arrayType.get()))
                    algoTimes.append(times)
                timesList.append(algoTimes)

            # check if any algorithms were selected or not: if not selected then show an error message
            if not algoNameList:
                self.fig.clear()
                self.canvas.draw()
                messagebox.showerror("No Algorithms Selected", "Please select at least one algorithm to run the benchmark.")
                return

            # Plot the main graph which is placed on the left
            plot_graph(self.fig, self.canvas, algoNameList, sizeList, timesList, "Sorting Algorithm Performance")
            self.lastResults = (sizeList, algoNameList, timesList)
            self.statusText.set("Done.")

            # Check if the show individual graphs option is enabled: if enabled then plot the individual graphs
            if self.scrollBarStatus.get():

                for i, algo_name in enumerate(algoNameList):

                    fig = Figure(figsize=(5, 4), dpi=100)

                    graphBox = ttk.Frame(self.graphFrame)
                    graphBox.pack(fill=tk.BOTH, expand=True, pady=15)
                    canvas = FigureCanvasTkAgg(fig, master=graphBox)
                    NavigationToolbar2Tk(canvas, graphBox)


                    plot_graph(fig, canvas, [algo_name], sizeList, [timesList[i]], f"{algo_name} Performance")
                    graph_widget = canvas.get_tk_widget()
                    graph_widget.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)



            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred while running the benchmark: {e}")

    # Export the latest benchmark as a table: one row per input size, one column per algorithm
    def export_results(self):
        if not self.lastResults:
            messagebox.showerror("No Results", "Please run the benchmark before exporting.")
            return

        filePath = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv")], initialfile="benchmark_results.csv")
        if not filePath:
            return

        sizeList, algoNameList, timesList = self.lastResults
        with open(filePath, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Input Size (n)"] + [f"{name} (ms)" for name in algoNameList])
            for i, n in enumerate(sizeList):
                writer.writerow([n] + [f"{times[i]:.4f}" for times in timesList])

        messagebox.showinfo("Export Complete", f"Results saved to {filePath}")