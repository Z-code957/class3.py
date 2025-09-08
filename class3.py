"""1.Event Handler
Outline:
Write a program to handle the events of Keypress and Button click using the Python library Tkinter."""
"""from tkinter import *
#Create window
window = Tk()
window.title("Event Handeler")
window.geometry("100x100")
#Event handler for key press
def handle_keypress(event):
    #Print the character associated to the key pressed
    print(event.char)
#blind keypress event to handle keypress()
window.bind("<Key>", handle_keypress)
#event handler for button click
def handle_click(event):
    print("\nThe button was clicked!")

button = Button(text="Click me!")
button.pack()
# Bind click event to handle_click()
button.bind("<Button-1>", handle_click)

window.mainloop()"""

"""2.Virus Detected
Outline:
Create a Tkinter Application which consists of a root window
with a button (with text Scan for the virus).
When this button is clicked,
 it will generate a message box that shows a warning: Stop! Virus Found."""
from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("200x200")

def msg():
    messagebox.showwarning("Alert", "Stop! Virus Found.")

button = Button(root, text="Scan for Virus", command=msg)
button.place(x=40, y=80)

root.mainloop()