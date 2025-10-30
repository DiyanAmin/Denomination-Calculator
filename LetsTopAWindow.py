from tkinter import *

r=Tk()
r.geometry('400x200')
r.title('Using top windows')

def topwindow():
    top=Toplevel()
    top.geometry('200x100')
    top.title('Top Level Window')

    aLabel=Label(top,text='This is a top window').pack(pady=10)
    top.mainloop

activate=Button(r,text='Open top window',command=topwindow).pack(pady=10)

r.mainloop()