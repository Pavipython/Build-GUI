from tkinter import *
from tkinter.ttk import Combobox

window=Tk()
window.geometry("800x500")
window.config(background="orange")
window.title("Pizza app")

header=Label(window,text="Pizza order generator",font=("Arial",20))
header.place(x=150,y=0)

switch=StringVar()
switch.set("small")

number=IntVar()

def deliver():
    price=0
# The user takes fruit from the spinbox can be obtained using "get()" function 
    pizza=sb1.get()
    if pizza=="chicken":
        price=4
    if pizza=="mushroom":
        price=2
    if pizza=="onions":
        price=1
    if pizza=="tomatos":
        price=3
    if pizza=="red chillies":
        price=3
    if pizza=="pepperoni":
        price=5

    quantity=int(dropdown.get())

    size=switch.get()

    total=price*quantity

    totalprice.config(text="the total price you have to pay is : "+str(total))

    order.config(text="you have ordered: "+" "+str(pizza)+" "+str(quantity)+" "+str(size))


pizzachoice=Label(window,text="Choose a pizza topping :",font=("Arial",20))
pizzachoice.place(x=10,y=100)
sb1=Spinbox(window,values=("chicken","mushrooms","onions","tomatos","red chillies","pepperoni"),font=("Comic sans",15))
sb1.place(x=350,y=100)

quantity=Label(window,text="How many pizzas :",font=("Arial",20))
quantity.place(x=10,y=160)

dropdown=Combobox(window,textvariable=number,font=(25), width=30, height=100)

dropdown["values"]=list(range(1,13))

dropdown.place(x=245,y=170)

radio1=Radiobutton(window,text="small",font=("Arial",25),variable=switch,value="small")
radio1.place(x=650,y=100)

radio2=Radiobutton(window,text="medium",font=("Arial",25),variable=switch,value="medium")
radio2.place(x=650,y=170)

radio2=Radiobutton(window,text="large",font=("Arial",25),variable=switch,value="large")
radio2.place(x=650,y=240)

total=Button(window,text="submit",font=("Calibre",20),command=deliver)
total.place(x=200,y=300)

totalprice=Label(window,text="total price: ",font=("Calibre",20))
totalprice.place(x=260,y=450)

order=Label(window,text="order: ",font=("calibre",20))
order.place(x=300,y=375)

window.mainloop()