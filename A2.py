#import neccesary libraries
from tkinter import *
from datetime import date

#create window
root = Tk()
root.title('Getting Started with Widgets')
root.geometry('400x300')

#add widgets
#add label
lbl = Label(text="Hey There!", fg="white", bg="#072F5F", height=1, width=300)

#add label for getting name as input from user
#use entry widget create text box for user to enter details
name_lbl = Label(text="Full Name", bg="#3895D3")
name_entry = Entry()

#function to display a message
def display():
    #read input given by user
    name = name_entry.get()
    #declaring global variable
    #dto make it accesssible anywhere in program
    global Message
    message = "Welcome to the Application! \nToday's date is:"
    greet = "Hello "+name+"\n"
    #display details in text box
    #specify where to add details inside text box
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

#add text widget to display info/messages
text_box = Text(height=3)

#add button and give value of command as name of the function
#press button, display function will be cal automatically
btn = Button(text="Begin", command=display, height=1, bg="#1261A0", fg='white')

#organize all widgets in window
lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

#start GUI evennt loop
root.mainloop()