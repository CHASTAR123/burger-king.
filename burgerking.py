from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
from time import strftime

screen = Tk()
screen.title('Burger King')
screen.geometry('600x800')
screen.config(background='cyan')

Label(screen, text = 'Welcome to Burger King', font= ('arial', 15, 'bold'), background= 'cyan', border= 20, borderwidth= 5 ,relief= 'sunken').grid(pady = 20,row =0, column= 1)

Label(screen, text = 'Select your Burger').grid(row = 1, column = 1)
Label(screen, text = 'Select the Toppings').grid(row = 2, column = 0)
Label(screen, text = 'Select the Burger Size').grid(row = 2, column = 3)

Burger = Combobox(screen, values= [1, 2]).grid(row = 1, column = 2)

screen.mainloop()