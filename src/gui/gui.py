import tkinter as tk
from tkinter import ttk
from src.gui.tabs.algorithmAnalyzerTab import AnalyzeTab
from src.gui.tabs.singleArrayAnalysisTab import SingleArrayAnalysisTab
from src.gui.tabs.homeTab import HomeTab

def on_close(root):
    root.destroy()
    root.quit()


def gui():
    root = tk.Tk()
    root.geometry("1200x800")
    root.title("Sorting Algorithm Analyzer and Visualizer")

    # Create the tab container
    notebook = ttk.Notebook(root)
    notebook.pack(fill=tk.BOTH, expand=True)

    home_tab = HomeTab(notebook)
    analyze_tab = AnalyzeTab(notebook)
    single_array_analysis_tab = SingleArrayAnalysisTab(notebook)

    notebook.add(home_tab, text="Home")
    notebook.add(analyze_tab, text="Analyze and Graph")
    notebook.add(single_array_analysis_tab, text="Single Array Analysis")
    notebook.select(single_array_analysis_tab)


    root.protocol("WM_DELETE_WINDOW", lambda: on_close(root))
    root.mainloop()