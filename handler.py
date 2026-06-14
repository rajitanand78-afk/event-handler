from tkinter import *
w=Tk()
w.geometry("100x100")
w.title("EVENTS!!!")
def handle_kp(event):
    print(event.char)
w.bind("<Key>",handle_kp)
def handle_pressed(event):
    print("THE BUTTON WAS CLICKED")
b=Button(text="CLICK ME")
b.pack()
b.bind("<Button-1>",handle_pressed)
w.mainloop()       