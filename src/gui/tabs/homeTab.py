import tkinter as tk
from tkinter import ttk

class HomeTab(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        self.create_widgets()

    def create_widgets(self):
        self.TitleFrame = ttk.Frame(self, padding=10)
        self.TitleFrame.pack(fill=tk.X, padx=10, pady=10)


        title_font = ("Helvetica", 24, "bold")
        ttk.Label(self.TitleFrame, text="Sorting Algorithm", font=title_font).pack()
        ttk.Label(self.TitleFrame, text="Analyzer and Visualizer", font=title_font).pack()

        self.howToUseLabelFrame = ttk.Frame(self, padding=10)
        self.howToUseLabelFrame.pack(fill=tk.X, padx=20, pady=10,)

        how_to_use_font = ("Helvetica", 18, "bold")
        ttk.Label(self.howToUseLabelFrame, text="How to Use", font=how_to_use_font).pack(anchor=tk.W, pady=5)
        ttk.Label(self.howToUseLabelFrame, text="1. Navigate through the tabs to access different features.").pack(anchor=tk.W, pady=5)
        ttk.Label(self.howToUseLabelFrame, text="2. Use the 'Analyze and Graph' tab to compare sorting algorithms.").pack(anchor=tk.W, pady=5)
        ttk.Label(self.howToUseLabelFrame, text="3. Use the 'Pivot Analysis' and 'Single Array Analysis' tabs for advanced analysis (coming soon).").pack(anchor=tk.W, pady=5)

        self.NavigationLabelFrame = ttk.Frame(self, padding=10)
        self.NavigationLabelFrame.pack(fill=tk.X, padx=20, pady=10)

        navigation_font = ("Helvetica", 18, "bold")
        ttk.Style().configure("Nav.TButton", font=navigation_font)
        analyzeAndGraphButton = ttk.Button(self.NavigationLabelFrame, text="Analyze and Graph", style="Nav.TButton", command=lambda: self.parent.select(self.parent.tabs()[1]))
        pivotAnalysisButton = ttk.Button(self.NavigationLabelFrame, text="Pivot Analysis", style="Nav.TButton", command=lambda: self.parent.select(self.parent.tabs()[2]))
        pivotAnalysisButton.pack(side=tk.LEFT, padx=5)
        singleArrayAnalysisButton = ttk.Button(self.NavigationLabelFrame, text="Single Array Analysis", style="Nav.TButton", command=lambda: self.parent.select(self.parent.tabs()[3]))
        singleArrayAnalysisButton.pack(side=tk.LEFT, padx=5)
        analyzeAndGraphButton.pack(side=tk.LEFT, padx=5)