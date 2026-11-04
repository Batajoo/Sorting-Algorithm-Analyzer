import tkinter as tk
from tkinter import ttk

class HomeTab(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.create_widgets()

    def create_widgets(self):
        ttk.Label(self, text="Welcome to the Sorting Algorithm Analyzer and Visualizer!").pack(pady=20)

        self.IntroductionLabelFrame = ttk.LabelFrame(self, text="Introduction", padding=10)
        self.IntroductionLabelFrame.pack(fill=tk.X, padx=10, pady=10)

        ttk.Label(self.IntroductionLabelFrame, text="This application allows you to analyze and visualize various sorting algorithms. You can select different algorithms, input array sizes, and generate performance graphs to compare the algorithms.").pack(pady=10)