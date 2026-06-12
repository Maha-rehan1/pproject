from tkinter import *
from datetime import date
screen = Tk()
screen.title("Intro")
screen.geometry("500x700")

l1 = Label(text = "Intro to widgets",bg='black', foreground='white', width = 500, height=1)
l2 = Label(text = "enter your name",bg='red', foreground='black', width = 400, height=1)
e1 = Entry()
t1 = Text(height = 3)
def display():
    value = e1.get()
    m1 = 'Hello '+value +"\n"
    m2 = 'Welcome to my first application \nTodays date is '
    t1.insert(END,m1)
    t1.insert(END,m2)
    t1.insert(END,date.today())
b1 = Button(text = 'CLICK ME!!', command = display)
l1.pack()
l2.pack()
e1.pack()
b1.pack()
t1.pack()
screen.mainloop()