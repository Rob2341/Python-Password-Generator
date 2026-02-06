import numbers
import random
from tkinter import messagebox
from tkinter import *

#Define user interface
password_gen = Tk()
password_gen.geometry("350x200")
password_gen.title("Password Generator")

#Input widgets
title_label = Label(password_gen, text="Password Generator", font=("Arial", 16))
title_label.pack()

length_label = Label(password_gen, text="Enter password length:")
length_label.place(x=10, y=40)
length_entry = Entry(password_gen, width=3)
length_entry.place(x=150, y=40)

#Generate password button
password_button = Button(password_gen, text="Generate Password", command=lambda: generate_password())
password_button.place(x=100, y=100)
# character set used for generating passwords
character_string = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"

# Entry for number of passwords to generate
repeat_label = Label(password_gen, text="Number to create:")
repeat_label.place(x=10, y=70)
repeat_entry = Entry(password_gen, width=3)
repeat_entry.place(x=150, y=70)

# variable for displaying password
password_v = StringVar()

def generate_password():
    try:
        repeat = int(repeat_entry.get())
        length = int(length_entry.get())
    except:
        messagebox.showerror(message="Please enter required inputs")
        return
    
    if repeat == 1:
        password = random.sample(character_string, length)
    else:
        password = random.choices(character_string, k=length)

    password = ''.join(password)
    password = "Created password:" + str(password)

    password_v.set(password)
    
    password_label = Entry(password_gen, bd=0, bg='gray', textvariable=password_v, state="readonly")
    password_label.place(x=10, y=140, height=50, width=320)