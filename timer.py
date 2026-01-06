from tkinter import *

screen = Tk()
screen.title('Timer')
screen.geometry('600x400')
screen.config(background='cyan')

hour = StringVar()
mins = StringVar()
sec = StringVar()

hour.set('00')
mins.set('00')
sec.set('00')

Label(screen, text='TIMER', bg='grey', font=('Arial', 20)).pack(pady=20)

Entry(screen,textvariable=hour, width=5, font=('Arial', 18)).pack()
Entry(screen,textvariable=mins, width=5, font=('Arial', 18)).pack()
Entry(screen, textvariable=sec, width=5, font=('Arial', 18)).pack()

def start_timer():
    total_seconds = int(hour.get())*3600 + int(mins.get())*60 + int(sec.get())
    def countdown(t):
        try:
            if t >= 0:
                m,s = divmod(t,60)
                h, m = divmod(m, 60)
                # h =t // 3600
                # m =(t % 3600) // 60
                # s =t % 60
                hour.set(str(h))
                mins.set(str(m))
                sec.set(str(s))
                screen.after(1000,countdown, t-1)
        except(e):
            print('The exeption is ', e)
            Label(screen, text = e).pack()

    countdown(total_seconds)        

Button(screen, text='START', font=('Arial', 15), command=start_timer).pack(pady=20)

screen.mainloop()
