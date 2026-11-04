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