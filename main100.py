# import necessary libaries
from tkinter import *

# setting up Main Window
root = Tk()
root.geometry("400x300")
root.title("main")

# function to open New (top Level) Window
def topwin():
    # setting Top Window
    top = Toplevel()
    top.geometry("180x100")
    top.geometry("toplevel")

    # adding a label widget to Top Window
    l2 = Label(top, text="This is toplevel window")
    l2.pack()

    top.mainloop()

# Adding a label and button Widget to Root (Main) Window
l1 = Label(root, text="This is root window")
btn = Button(root, text="click here to open another window", command=topwin)

#Arranging widgets
l1.pack()
btn.pack()

root.mainloop()