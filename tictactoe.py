from tkinter import*
from tkinter import messagebox 

root = Tk()

allbtns = []

currentplayer = "X"
winner = ""
xscore = 0
oscore = 0

def clear():
    for r in range(3):
        for a in range(3):
            allbtns[r][a]["text"] = ""


def select(r,a):
    global currentplayer
    global xscore
    global oscore
    print(currentplayer)
    if allbtns[r][a]["text"] == "" :
        allbtns[r][a]["text"] = currentplayer
    if Winner():
        messagebox.showinfo("Winner", "There is a Winner: "+currentplayer)
        if currentplayer == "X":
            xscore = xscore + 1
        if currentplayer == "O":
            oscore = oscore + 1
        xscorelabel = Label(root, text = "X: "+str(xscore))
        oscorelabel = Label(root, text = "O: "+str(oscore))
        xscorelabel.grid(column=1, row=3)
        oscorelabel.grid(column=1, row = 4)
        
        clear()
    elif tie():
        messagebox.showinfo("Tie","Tie")
        clear()
    else:
        if currentplayer == "X":
            currentplayer = "O"
        else:
            currentplayer = "X"
def tie():
    for r in range(3):
        for a in range(3):
            if allbtns[r][a]["text"] != "":
                return True
            else:
                return False
    


def Winner():
    for r in range(3):
        if allbtns[r][0]["text"] == allbtns[r][1]["text"] == allbtns[r][2]["text"] != "":
            return True
    for a in range(3):
        if allbtns[0][a]["text"] == allbtns[1][a]["text"] == allbtns[2][a]["text"] != "":
            return True
        
    if allbtns[0][0]["text"] == allbtns[1][1]["text"] == allbtns[2][2]["text"] != "":
        return True
    elif allbtns[0][2]["text"] == allbtns[1][1]["text"] == allbtns[2][0]["text"] != "":
        return True
    
    else:
        return False


for r in range(3):
    row = []
    for a in range(3):
        btn = Button(root, text = "", font = ("Calibri", 40), width = 6, height= 2, bg = "light grey", command = lambda r = r, a = a: select(r,a))
        btn.grid(row = r, column=a)
        row.append(btn)
    allbtns.append(row)








root.mainloop()
    