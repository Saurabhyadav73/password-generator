from tkinter import *
import random

# --- Setup main window ---
obj = Tk()
obj.title("Secure Password Generator")
obj.geometry("600x600+400+200")   # Width x Height + Position

# --- Character sets ---
num = list("0123456789")
upper = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
lower = list("abcdefghijklmnopqrstuvwxyz")
specialchar = list("`~!@#$%^&*()_+-=[]{}|/;:,<.>?")
allchar = upper + lower + num + specialchar

# --- Widgets ---
Label(text='Length:', font=("Arial", 12)).place(x=100, y=20)

E = Text(height=1, width=40)
E.place(x=160, y=20)

T = Text(width=65, height=25)
T.place(x=30, y=120)

# --- Helper function to update output ---
def show_password(password):
    T.delete('1.0', END)
    T.insert(END, password)

# --- Generators ---
def simple(n):
    try:
        n = int(n)
    except ValueError:
        show_password("Please enter a valid number for length!")
        return
    password = "".join(random.choice(upper + lower + num) for _ in range(n))
    show_password(password)

def complex_pwd(n):
    try:
        n = int(n)
    except ValueError:
        show_password("Please enter a valid number for length!")
        return
    password = "".join(random.choice(allchar) for _ in range(n))
    show_password(password)

# --- Buttons ---
B_simple = Button(obj, text='Simple', 
                  command=lambda: simple(E.get("1.0", 'end-1c')))
B_simple.place(x=200, y=80)

B_complex = Button(obj, text='Complex', 
                   command=lambda: complex_pwd(E.get("1.0", 'end-1c')))
B_complex.place(x=350, y=80)

# --- Main loop ---
obj.mainloop()
