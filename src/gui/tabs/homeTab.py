import tkinter as tk
from tkinter import ttk

# One card for each tab. The title must match the tab name so the Open button can find it
TAB_CARDS = [
    {
        "title": "Single Array Analysis",
        "description": "Run every algorithm on one array and rank them by speed.",
        "howToUse": [
            "Choose Generate Random Array and set a size, or enter numbers manually.",
            "Tick the sorting algorithms you want to compare.",
            "Pick at least one Quick Sort pivot.",
            "Click Analyze Array and read the ranked results.",
        ],
        "features": [
            "Random or comma-separated manual input",
            "6 algorithms timed on the same array",
            "Regular (Last) & Median of Three quick sort",
            "Results ranked fastest to slowest (ms)",
            "Preview of the sorted output",
        ],
    },
    {
        "title": "Multi-Array Analysis",
        "description": "Benchmark across many input sizes and plot how time grows.",
        "howToUse": [
            "Enter Input Sizes separated by commas.",
            "Select the algorithms to benchmark.",
            "Choose an Array Type: Random, Sorted or Reversed.",
            "Click Start Benchmark to draw the graph.",
        ],
        "features": [
            "Main comparison graph of time vs size",
            "Optional individual graph per algorithm",
            "Best / worst case testing via array type",
            "Zoom, pan and save the plot as an image",
            "Export the results table to CSV",
        ],
    },
]

# Rows of the complexity table: (algorithm, best, average, worst)
COMPLEXITY_TABLE = [
    ("Bubble Sort", "O(n²)", "O(n²)", "O(n²)"),
    ("Insertion Sort", "O(n)", "O(n²)", "O(n²)"),
    ("Selection Sort", "O(n²)", "O(n²)", "O(n²)"),
    ("Heap Sort", "O(n log n)", "O(n log n)", "O(n log n)"),
    ("Merge Sort", "O(n log n)", "O(n log n)", "O(n log n)"),
    ("Quick Sort (regular)", "O(n log n)", "O(n log n)", "O(n²)"),
    ("Quick Sort (median-of-three)", "O(n log n)", "O(n log n)", "O(n²), rarely"),
]


class HomeTab(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.create_widgets()

    def create_widgets(self):
        # Title
        self.TitleFrame = ttk.Frame(self, padding=(20, 10, 20, 5))
        self.TitleFrame.pack(fill=tk.X)

        ttk.Label(self.TitleFrame, text="Sorting Algorithm Analyzer & Visualizer", font=("Helvetica", 26, "bold")).pack(anchor=tk.W)
        ttk.Separator(self.TitleFrame, orient=tk.HORIZONTAL).pack(fill=tk.X)

        # Tabs: one card for each tab, side by side
        tabsFrame = ttk.Frame(self, padding=(20, 5))
        tabsFrame.pack(fill=tk.X)
        ttk.Label(tabsFrame, text="Tabs").grid(row=0, column=0, sticky=tk.W, padx=5, pady=(5, 3))
        for column, card in enumerate(TAB_CARDS):
            tabsFrame.columnconfigure(column, weight=1, uniform="tabs")
            self.create_tab_card(tabsFrame, column, card)

        # Complexity table across the full width
        tableFrame = ttk.Frame(self, padding=(20, 5))
        tableFrame.pack(fill=tk.X)
        ttk.Label(tableFrame, text="Time Complexity").pack(anchor=tk.W, padx=5, pady=(5, 3))
        self.create_complexity_table(tableFrame)

    def create_tab_card(self, parent, column, card):
        cardFrame = ttk.LabelFrame(parent, padding=12)
        cardFrame.grid(row=1, column=column, sticky=tk.NSEW, padx=5)

        # Top part: title, description and Open button
        topFrame = ttk.Frame(cardFrame)
        topFrame.pack(fill=tk.X)
        textFrame = ttk.Frame(topFrame)
        textFrame.pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Label(textFrame, text=card["title"], font=("Helvetica", 18, "bold")).pack(anchor=tk.W)
        ttk.Label(textFrame, text=card["description"]).pack(anchor=tk.W, pady=(3, 0))
        ttk.Button(topFrame, text="Open →", command=lambda: self.open_tab(card["title"])).pack(side=tk.RIGHT, anchor=tk.N, padx=5)

        ttk.Separator(cardFrame, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=8)

        # Bottom part: How to Use on the left, Features on the right
        bottomFrame = ttk.Frame(cardFrame)
        bottomFrame.pack(fill=tk.X)
        bottomFrame.columnconfigure(0, weight=1, uniform="cardColumns")
        bottomFrame.columnconfigure(1, weight=1, uniform="cardColumns")

        howToUseFrame = ttk.Frame(bottomFrame)
        howToUseFrame.grid(row=0, column=0, sticky=tk.NW, padx=(0, 10))
        ttk.Label(howToUseFrame, text="HOW TO USE", font=("Helvetica", 12, "bold")).grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 5))
        for number, step in enumerate(card["howToUse"], start=1):
            ttk.Label(howToUseFrame, text=f"{number}.", font=("Helvetica", 13, "bold")).grid(row=number, column=0, sticky=tk.NW, padx=(0, 6), pady=3)
            ttk.Label(howToUseFrame, text=step, wraplength=225).grid(row=number, column=1, sticky=tk.W, pady=3)

        featuresFrame = ttk.Frame(bottomFrame)
        featuresFrame.grid(row=0, column=1, sticky=tk.NW)
        ttk.Label(featuresFrame, text="FEATURES", font=("Helvetica", 12, "bold")).grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 5))
        for row, feature in enumerate(card["features"], start=1):
            ttk.Label(featuresFrame, text="•").grid(row=row, column=0, sticky=tk.NW, padx=(0, 6), pady=3)
            ttk.Label(featuresFrame, text=feature, wraplength=225).grid(row=row, column=1, sticky=tk.W, pady=3)

    def open_tab(self, tabName):
        for tab in self.parent.tabs():
            if self.parent.tab(tab, "text") == tabName:
                self.parent.select(tab)

    def create_complexity_table(self, parent):
        tableFrame = ttk.LabelFrame(parent, padding=10)
        tableFrame.pack(fill=tk.X, padx=5)

        # Grid layout: text goes in the even rows/columns, border lines go in the odd ones between them
        headers = ["Algorithm", "Best", "Average", "Worst"]
        lastRow = len(COMPLEXITY_TABLE) * 2
        lastColumn = (len(headers) - 1) * 2

        for column, header in enumerate(headers):
            tableFrame.columnconfigure(column * 2, weight=1)  # let the text columns stretch to fill the width
            ttk.Label(tableFrame, text=header, font=("Helvetica", 13, "bold")).grid(row=0, column=column * 2, sticky=tk.W, padx=8, pady=3)

        for row, rowValues in enumerate(COMPLEXITY_TABLE, start=1):
            algorithm, best, average, worst = rowValues
            ttk.Label(tableFrame, text=algorithm, font=("Helvetica", 14, "bold")).grid(row=row * 2, column=0, sticky=tk.W, padx=8, pady=3)
            for column, complexity in enumerate([best, average, worst], start=1):
                ttk.Label(tableFrame, text=complexity, font=("Menlo", 13)).grid(row=row * 2, column=column * 2, sticky=tk.W, padx=8, pady=3)

        # Horizontal line under every row except the last
        for row in range(1, lastRow, 2):
            ttk.Separator(tableFrame, orient=tk.HORIZONTAL).grid(row=row, column=0, columnspan=lastColumn + 1, sticky=tk.EW)

        # Vertical line between every column
        for column in range(1, lastColumn, 2):
            ttk.Separator(tableFrame, orient=tk.VERTICAL).grid(row=0, column=column, rowspan=lastRow + 1, sticky=tk.NS)
