import tkinter as tk
import tkinter.messagebox as msg

r=tk.Tk()
r.geometry('400x400')
r.title('Password Strength Checker')

def check():
    password=str(passwordENT.get())

    passwordLength=len(password)
    
    if passwordLength<=5:
        msg.showinfo('Strength','Your password strength is Weak')
    
    elif passwordLength in range(6,9):
        msg.showinfo('Strength','Your password strength is Medium')
    
    elif passwordLength in range(8,12):
        msg.showinfo('Strength','Your password strength is Strong')
    
    elif passwordLength>=12:
        msg.showinfo('Strength','Your password strength is Very Strong')

passwordENT=tk.Entry(r,show='*')
passwordENT.pack(pady=10)

checkStrength=tk.Button(r,text='Check strength',command=check).pack(pady=10)

r.mainloop()