from tkinter import *
from tkinter.ttk import *

root = Tk()

root.title("Mathematical Table generator")

def generate():
    table = ""
    value = endVal.get()
    for i in range(value+1):
        table += str(theNum.get())+" X "+str(i)+" = "+str(theNum.get()*i)+"\n"
    table_label.config(text = table)

title_label = Label(root,text = "Mathematical Table")
title_label.grid(row = 0, column = 0, columnspan = 3, pady = 25)

n_label = Label(root,text = "Number and Range:  ")
n_label.grid(row=1,column = 0,padx=10)

theNum = IntVar()
numbers = Combobox(root,textvariable = theNum, width = 5)
numbers['values'] = tuple(range(101))
numbers.grid(row = 1,column = 1)

generate_btn = Button(root,text = "Generate",command = generate)
generate_btn.grid(row=4,column = 1)

endVal = IntVar()
r10 = Radiobutton(root,text="10",variable = endVal,value = 10)
r10.grid(row=1,column=2,padx=30)
r20 = Radiobutton(root,text="20",variable = endVal,value = 20)
r20.grid(row=2,column=2)
r30 = Radiobutton(root,text="30",variable = endVal,value = 30)
r30.grid(row=3,column = 2)

endVal.set(10)

table_label = Label(root,anchor = CENTER)
table_label.grid(row=5,column = 1,pady = 25)

root.mainloop()
