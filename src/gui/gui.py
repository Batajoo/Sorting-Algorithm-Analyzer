import tkinter as tk
from tkinter import ttk
from src.gui.tabs.multiArrayAnalysisTab import MultiArrayAnalysisTab
from src.gui.tabs.singleArrayAnalysisTab import SingleArrayAnalysisTab
from src.gui.tabs.homeTab import HomeTab

def on_close(root):
    root.destroy()
    root.quit()


def gui():
    root = tk.Tk()
    root.geometry("1300x800")
    root.title("Sorting Algorithm Analyzer and Visualizer")

    # Create the tab container
    notebook = ttk.Notebook(root)
    notebook.pack(fill=tk.BOTH, expand=True)

    home_tab = HomeTab(notebook)
    multi_array_analysis_tab = MultiArrayAnalysisTab(notebook)
    single_array_analysis_tab = SingleArrayAnalysisTab(notebook)

    notebook.add(home_tab, text="Home")
    notebook.add(single_array_analysis_tab, text="Single Array Analysis")
    notebook.add(multi_array_analysis_tab, text="Multi-Array Analysis")
    notebook.select(home_tab)


    root.protocol("WM_DELETE_WINDOW", lambda: on_close(root))
    root.mainloop()