from tkinter import *
from tkinter import messagebox
w=Tk()
w.geometry("200x200")
def msg():
    messagebox.askyesnocancel("ALERT","VIRUS FOUND")
b=Button(w,text="SCAN FOR VIRUS",command=msg)
b.pack()
w.mainloop()    