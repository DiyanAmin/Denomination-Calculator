import tkinter as tk
from tkinter import messagebox as msg

r=tk.Tk()
r.geometry('200x100')
r.title('Denominations Calculator')

def TheProccess():
    amountNum=int(amount.get())

    twoK=int(amountNum/2000)
    fiveHUND=int((amountNum%2000)/500)
    oneHUND=int((amountNum%500)/100)

    msg.showinfo('Denominations',f'You need\n{twoK} ₹2000 notes\n\n{fiveHUND} ₹500 notes\n\n{oneHUND} ₹100 notes')

amount=tk.Entry(r)
amount.pack(pady=10)
calculate=tk.Button(r,text='Calculate Denominations',command=TheProccess).pack(pady=10)

r.mainloop()