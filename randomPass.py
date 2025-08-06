import tkinter as tk
import random

def make_password():
    length = int(entry.get())
    chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'
    password = ''.join(random.choice(chars) for _ in range(length))
    label.config(text=f"Password: {password}")

root = tk.Tk()
root.title("Simple Password Generator")
root.geometry("400x400")

entry = tk.Entry(root)
entry.pack()

button = tk.Button(root, text="Generate Password", command=make_password)
button.pack()

label = tk.Label(root, text="")
label.pack()

root.mainloop()