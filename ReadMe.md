# Sorting Algorithm Analyzer & Visualizer

CSE 3318 Final Project (Project 1: Sorting Algorithms) by Sanjiv

A desktop app (Python + Tkinter) that implements six sorting algorithms from scratch, times them, and compares how their running time grows with input size. Quick Sort is implemented two ways: regular (last element as pivot) and Median of Three.

---
## Project Structure

```
.
├── Project Report                                  #Project Report Directory
│   ├── Excel Tables                                #Excel Table for all the experiement (Random, Sorted, Reversed)
│   │   ├── experimentResult-RandomArray.xlsx
│   │   ├── experimentResult-ReversedArray.xlsx
│   │   └── experimentResult-SortedArray.xlsx
│   ├── Line Graphs                                 #Line graphs of time vs input size for each experiment
│   │   ├── experimentResult-RandomArray.png
│   │   ├── experimentResult-ReversedArray.png
│   │   └── experimentResult-SortedArray.png
│   └── Project Report.docx                         #Final project report
├── ReadMe.md                                       #Project overview, setup and usage
├── requirements.txt                                #Python packages needed (matplotlib)
└── src                                             #Source code
    ├── gui                                         #GUI code (Tkinter)
    │   ├── graph.py                                #Draws the line graphs and bar graph (matplotlib)
    │   ├── gui.py                                  #Main window and tabs
    │   └── tabs                                    #One file for each tab
    │       ├── homeTab.py                          #Home tab
    │       ├── multiArrayAnalysisTab.py            #Multi-Array Analysis tab
    │       └── singleArrayAnalysisTab.py           #Single Array Analysis tab
    ├── inputArrayGenerator.py                      #Random / sorted / reversed input array generator
    ├── main.py                                     #Entry point: starts the GUI
    └── sortingAlgorithms.py                        #All sorting algorithms (from scratch)
```

---
## Setup and Running

**Requirements:** Python 3.10 or newer, with Tkinter (On Homebrew, run `brew install python-tk`).

Run all commands from the `FinalProject` folder.

**1. Create a virtual environment**

```bash
python3 -m venv .venv
```

**2. Activate it**

macOS / Linux:
```bash
source .venv/bin/activate
```

Windows:
```bat
.venv\Scripts\activate
```

**3. Install the dependencies**

```bash
pip install -r requirements.txt
```

`matplotlib` is only used to draw the graphs. The sorting algorithms do not use any packages.

**4. Run the app**

```bash
python -m src.main
```

Run it with `-m src.main` from the project folder (not `python src/main.py`), because the code imports modules as `src.…`.

---

## Developer Mode (auto-restart on save)

Restarts the app every time a `.py` file is saved:

```bash
pip install watchdog
.venv/bin/watchmedo auto-restart \
    --patterns="*.py" \
    --recursive \
    --ignore-patterns="*/__pycache__/*" \
    --debounce-interval=1 \
    -- .venv/bin/python -m src.main
```

---

## Algorithms

All sorting algorithms are written from scratch in `src/sortingAlgorithms.py`. No sorting libraries are used. Each function sorts the list in place and returns the time it took in milliseconds.

    1. Bubble Sort
    2. Insertion Sort
    3. Selection Sort
    4. Quick Sort (Normal and Median of 3)
    5. Merge Sort
    6. Heap Sort

---

## Inputs

Inputs are never hard-coded. `src/inputArrayGenerator.py` generates arrays of any size as **Random**, **Sorted** or **Reversed** data, and the Single Array Analysis tab also accepts a manually typed array.


