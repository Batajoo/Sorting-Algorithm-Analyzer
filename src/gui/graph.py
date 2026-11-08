# plotListX - list of input size test case
# plotListY - list[list] of time after processing it with sorting algorithms
def plot_graph(fig, canvas, algoNameList, plotListX:list, plotListY:list[list], title:str):
    fig.clear()
    ax = fig.add_subplot(111)
    ax.set_title(title)

    for i, y in enumerate(plotListY):
        ax.plot(plotListX, y, label=algoNameList[i])
        
    ax.set_xlabel('input size (n)')
    ax.set_ylabel('time taken (ms)')
    
    if len(algoNameList) > 1:
        ax.legend()
   
    canvas.draw()

# algoNameList - names of the algorithms (one bar each)
# timesList - time taken (ms) by each algorithm, in the same order as algoNameList
def plot_bar_graph(fig, canvas, algoNameList:list, timesList:list, title:str):
    fig.clear()
    ax = fig.add_subplot(111)
    ax.set_title(title)

    # Algorithms on the x-axis, time on the y-axis
    ax.bar(algoNameList, timesList)
    ax.set_xlabel('algorithm')
    ax.set_ylabel('time taken (ms)')

    # Tilt the names so long ones like "Quick Sort (Median of Three)" don't overlap
    ax.tick_params(axis='x', labelrotation=45)
    for label in ax.get_xticklabels():
        label.set_horizontalalignment('right')

    fig.tight_layout()
    canvas.draw()
