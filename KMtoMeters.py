from tkinter import *
window=Tk()
window.geometry("800x800")
window.config(background="dark blue")
window.title("Temperature converter")

def KMtoM():
    Kilometers=int(Distant.get())
    Meters=Kilometers * 1000
    Answer.config(text="Kilometers to Meters is: "+str(Meters))

header=Label(window,text="Distant converter KM to M",font=("Arial",20))
header.place(x=250,y=30)

Instructions=Label(window,text="Pick a random Kilometer",font=("Arial",20))
Instructions.place(x=200,y=250)
Instructions2=Label(window,text="and convert it into Meters",font=("Arial",20))
Instructions2.place(x=250,y=280)

Distant=Entry(window,font=("Ariel",20))
Distant.place(x=250,y=100)

Answer=Label(window,font=("Ariel",20),text="KM to Meters = ")
Answer.place(x=200,y=165)

Submit=Button(window,text="submit",font=("Calibre",20),command=KMtoM)
Submit.place(x=350,y=350)

window.mainloop()
