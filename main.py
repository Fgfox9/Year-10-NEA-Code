from tkinter import *
import tkinter.font as font
import datastructures
from menu import *

datastructures.load_data()

BLUE = "ADD8E6"
PEACH = "FFCBA4"

# Creating the main menu
root = Tk()
root.title("Main Menu")
root['bg'] = '#FFCBA4'

# main = Label(root, text="Main Menu")
# main.grid(row=1, column=4,pady=15, padx=15)

view = Button(root, text="View Menu", bg='#0052CC', fg='#ffffff', bd=3, command=view_items)
view.grid(row=1, column=1,
          pady=15, padx=15)

myFont = font.Font(family="Helvetica", size=10, weight='bold')
view['font'] = myFont


new_user = Button(root, text="Create New Account", bg='#0052CC', fg='#ffffff', bd=3, command=user_sign_up)
new_user.grid(row=2, column=1,
              pady=15, padx=15)

myFont = font.Font(family="Helvetica", size=10, weight='bold')
new_user['font'] = myFont

log_in = Button(root, text="Log In", bg='#0052CC', fg='#ffffff', bd=3, command=user_log_in)
log_in.grid(row=3, column=1,
            pady=15, padx=15)

myFont = font.Font(family="Helvetica", size=10, weight='bold')
log_in['font'] = myFont

root.mainloop()