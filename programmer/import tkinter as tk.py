from tkinter import *
import tkinter as tk
root = tk.Tk()
root.geometry("400x400")
root.config(bg="black")

def sign_in():
    root.destroy()
    sign_in = tk.Tk()
    sign_in.geometry("400x400")
    sign_in.title("sign in")
    sign_in.config(bg="black")
    label2 = tk.Label(sign_in, text="enter your email: ")
    label2.pack()
    entry = tk.Entry(sign_in,fg="gray")
    entry.pack()
    sign_in.mainloop()
def sign_up():
    root.destroy()
    sign_up = tk.TK()
    sign_up.geometry("400x400")
    sign_up.title("sign up")
    sign_up.config(bg="black")
    
accounts = []
label = tk.Label(root,bg="black",fg="white",text="sign in or sign up")
label.pack()
button1 = tk.Button(root,text="sign in",command=sign_in)
button1.pack()
button2 = tk.Button(root,text="sign up",command=sign_up)
button2.pack()

root.mainloop()
