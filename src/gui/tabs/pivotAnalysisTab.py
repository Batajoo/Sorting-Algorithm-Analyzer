import tkinter as tk
from tkinter import messagebox, ttk

class PivotAnalysisTab(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.pivotOptions = ["First", "Last", "Middle", "Random"]
        self.arrayType = tk.StringVar()
        self.create_widgets()


    def create_widgets(self):
        leftControlFrame = ttk.Frame(self, borderwidth=3, relief="sunken")
        leftControlFrame.pack(side=tk.LEFT, padx=10, pady=10, fill=tk.Y)

        rightResultFrame = ttk.Frame(self, borderwidth=3, relief="sunken")
        rightResultFrame.pack(side=tk.RIGHT, padx=10, pady=10)

        titleFont = ("Helvetica", 18, "bold")
        ttk.Style().configure("Nav.TLabel", font=titleFont)
        ttk.Label(leftControlFrame, text="Input Options", style="Nav.TLabel").pack(padx=100, pady=20)

        arrayTypeSelectionFrame = ttk.Frame(leftControlFrame)
        arrayTypeSelectionFrame.pack(fill=tk.X, pady=10)

        
        arrayRadioFrame = ttk.Frame(arrayTypeSelectionFrame)
        arrayRadioFrame.pack(fill=tk.X, padx=100)

        ttk.Label(arrayRadioFrame, text="Select Array Type:").pack(fill=tk.X)
        
        ttk.Radiobutton(arrayRadioFrame, text="Sorted", variable=self.arrayType, value="sorted", command=self.enableArrayInputBox).pack(fill=tk.X)
        ttk.Radiobutton(arrayRadioFrame, text="Reverse", variable=self.arrayType, value="reverse", command=self.enableArrayInputBox).pack(fill=tk.X)
        ttk.Radiobutton(arrayRadioFrame, text="Random", variable=self.arrayType, value="random", command=self.disableArrayInputBox).pack(fill=tk.X)

        self.arrayInputBox = ttk.Entry(arrayTypeSelectionFrame)
        self.arrayInputBox.pack(fill=tk.X, padx=100, pady=10)
        


    def disableArrayInputBox(self):
        self.arrayInputBox.config(state="disabled")

    def enableArrayInputBox(self):
        self.arrayInputBox.config(state="normal")