from tkinter import *
from tkinter.ttk import Combobox

window=Tk()
window.geometry("500x400")
window.config(background="orange")
window.title("Pizza app")

header=Label(window,text="Pizza order generator",font=("Arial",15))
header.place(x=150,y=0)

switch=StringVar()
switch.set("blue")

pizzachoice=Label(window,text="Choose a pizza topping :",font=("Arial",15))
pizzachoice.place(x=10,y=100)

quantity=Label(window,text="How many pizzas :",font=("Arial",15))
quantity.place(x=10,y=160)

radio1=Radiobutton(window,text="blue",font=("Arial",20),variable=switch,value="blue")
radio1.place(x=230,y=230)

radio2=Radiobutton(window,text="red",font=("Arial",20),variable=switch,value="red")
radio2.place(x=500,y=230)

Submit=Button(window,text="submit",font=("Calibre",15))
Submit.place(x=200,y=330)

window.mainloop()