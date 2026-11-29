from tkinter import *
from tkinter.ttk import Combobox

window=Tk()
window.geometry("500x300")
window.config(background="green")
window.title("Times table generator")

number=IntVar()

def Num():
    table=""
    for i in range(1,11):
        table=table+str(number.get())+"x"+str(i)+"="+str(number.get()*i)+"\n"
    Answer.configure(text=table)

Answer=Label(window,text="",font=("Arial",13))
Answer.place(x=400,y=30)

header=Label(window,text="Timestable generator",font=("Arial",15))
header.place(x=150,y=0)

Instructions=Label(window,text="Generate new multiplications by adding new numbers ",font=("Arial",15))
Instructions.place(x=15,y=250)

dropdown=Combobox(window,textvariable=number,font=(20))
# Creates a dropdown list

dropdown["values"]=list(range(1,13))
# Apply a range of numbers in a list

dropdown.place(x=15,y=120)

Submit=Button(window,text="submit",font=("Calibre",15),command=Num)
Submit.place(x=15,y=170)

window.mainloop()
