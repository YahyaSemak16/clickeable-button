from tkinter import *

count = 0
def click():
    global count 
    count+=1
    label.config(text=count)

window = Tk()
window.title("click me!!")
window.geometry("340x340")

label = Label(window,
              text=count,
              font=("arial",20,"bold"))
label.pack()

button = Button(window,
                text="Click me!!",
                bg="#f5a442",
                font=("arial",50,"bold"),
                fg="#ffc800",
                activebackground="#f55442",
                activeforeground="#f6c206",
                command=click)
button.pack()

window.mainloop()