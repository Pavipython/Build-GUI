from tkinter import *

window=Tk()
window.geometry("800x450")
window.config(background="green")

switch=StringVar()
switch.set("blue")

button=Label(window,text="radio button",font=("Arial",20))
button.place(x=150,y=150)

radio1=Radiobutton(window,text="blue",font=("Arial",20),variable=switch,value="blue")
radio1.place(x=230,y=230)

radio2=Radiobutton(window,text="red",font=("Arial",20),variable=switch,value="red")
radio2.place(x=500,y=230)


window.mainloop()