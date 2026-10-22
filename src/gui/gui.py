import tkinter as tk
from src.graph import plot_graph

def gui():
    root = tk.Tk()
    root.geometry("800x600")
    root.title("Sorting Algorithm Analyzer and Visualizer")
    label = tk.Label(root, text="Sorting Algorithm Analyzer and Visualizer", font=("Helvetica", 16))
    label.pack(pady=20)

    button = tk.Button(root, text="Start", command=plot_graph)
    button.pack(pady=10)
    root.mainloop()