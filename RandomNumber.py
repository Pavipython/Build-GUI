from tkinter import *
import tkinter.messagebox
import random

window=Tk()
window.geometry("800x500")
window.config(background="light green")
window.title("Random number generator")

header=Label(window,text="Guess the number",font=("Arial",20))
header.place(x=240,y=0)

answer=random.randint(1,20)

def confirmname():
    names=nametext.get()
    tkinter.messagebox.showinfo("",names+" guess a number between 1 and 20")

def submitnum():
    numbers=int(numbertext.get())
    if numbers==answer:
        tkinter.messagebox.showinfo("","Correct answer")
    elif numbers>answer:
        tkinter.messagebox.showinfo("hint","number is larger")
    elif numbers<answer:
        tkinter.messagebox.showinfo("hint","number is smaller")


name=Label(window,text="Name: ",font=("Arial",20), fg=("blue"))
name.place(x=50,y=100)
nametext=Entry(window,font=("Arial",20))
nametext.place(x=200,y=100)

number=Label(window,text="Number: ",font=("Arial",20), fg="blue")
number.place(x=50,y=200)
numbertext=Entry(window,font=("Arial",20))
numbertext.place(x=200,y=200)

confirm=Button(window,text="Confirm name",font=("Arial",20),command=confirmname)
confirm.place(x=600,y=100)

Submit=Button(window,text="submit",font=("Calibre",20), fg="green",command=submitnum)
Submit.place(x=250,y=300)


window.mainloop()