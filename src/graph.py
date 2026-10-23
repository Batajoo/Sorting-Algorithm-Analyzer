# plotListX - list of input size test case
# plotListY - list[list] of time after processing it with sorting algorithms
def plot_graph(fig, canvas, algoNameList, plotListX:list, plotListY:list[list]):
    fig.clear()
    ax = fig.add_subplot(111)
    ax.set_title('Sorting Algorithm Performance')

    for i, y in enumerate(plotListY):
        ax.plot(plotListX, y, label=algoNameList[i])
        
    ax.set_xlabel('input size (n)')
    ax.set_ylabel('time taken (ms)')
    ax.legend()
    canvas.draw()