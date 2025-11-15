import tkinter
from tkinter import*
import tkinter.font as font
import tkinter.messagebox
import random

my_window = Tk()
my_window.title("Guess the number game")

def name():
    name_welcome = name_entry.get()
    tkinter.messagebox.showinfo("Well " + name_welcome + " Im thinking of a number between 1 and 20 ")


description = Label(text = 'Welcome to our game', font=font.Font(size = 20), fg= "black")
description.pack()

frame = Frame(my_window)
frame.pack(pady = 20)

message_one = Label(frame,text='what is your name ?: ', font= font.Font(size = 10),fg= "grey")
message_one.grid(row = 0, column = 0)

name_entry= Entry(frame)
name_entry.grid(row=1,column=0)   

message_two = Label(frame,text='Take a guess:')
message_two.grid(row=3,column=0)

guess_entry= Entry(frame)
guess_entry.grid(row=4,column=0)

ok_btn= Button(frame,text = 'OK', width = 5, fg = "black", bg="grey", bd = 0 , padx = 10, pady = 5, command = name)
ok_btn.grid(row=1,column=1)

guess_btn= Button(frame,text = 'Guess', width = 5, fg = "black", bg="grey", bd = 0 , padx = 10, pady = 5)
guess_btn.grid(row=4,column=1)

my_window.geometry('500x250')
my_window.mainloop()




