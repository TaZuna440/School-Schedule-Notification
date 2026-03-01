import datetime as dt
import tkinter as tk
from tkinter import messagebox
# import time

class Subject:
    def __init__(self,name,day,hour,minute):
        self.name = name
        self.day = day
        self.time = dt.time(hour,minute)

class Schedule:
    def __init__(self,root, subjects):
        self.root = root
        self.subjects = subjects

        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.wm_attributes('-type','splash')

        self.root.geometry("250x100+1000+640")
        self.root.configure(bg='#2c3e50')
        self.label = tk.Label(root, text="LOADING...", font=("Helvetica", 18, "bold"),fg="#ecf0f1", bg="#2c3e50")
        self.label.pack(expand=True)
        self.sub_label = tk.Label(root, text="Schedule Monitoring...", font=("Helvetica", 10),fg="#bdc3c7", bg="#2c3e50")
        self.sub_label.pack(expand=True)
        self.root.bind("<Button-3>", lambda e: root.destroy())
        self.update()

    def update(self):
        now = dt.datetime.now()
        current_day = now.strftime('%a').upper()
        current_time = now.time()
        self.label.config(text=now.strftime("%I:%M:%S %p"))
        self.root.after(1000, self.update)

        for sub in subjects:
            if sub.day == current_day and sub.time.hour == current_time.hour and sub.time.minute == current_time.minute:
                messagebox.showinfo("Class Alert", f"It's {sub.time.strftime('%I:%M %p')}! \n{sub.name} is starting.")
        self.root.after(1000, self.update)


if __name__ == '__main__':
    root = tk.Tk()
    subjects = [
        Subject('OOP', 'THU', 7, 30),
        Subject('LEAD4', 'THU', 10, 30),
        Subject('NET 2', 'FRI', 7, 30),
        Subject('PROFELECT', 'FRI', 10, 30),
        Subject('PATHFIT', 'FRI', 7, 30),
        Subject('INFOMGT', 'SAT', 7, 30),
        Subject('SYSARCH', 'SAT', 10, 30),
        Subject('SOSLIT', 'SAT', 2, 00),
        Subject('DATASTRUCT', 'SAT', 5, 00)
    ]
    app = Schedule(root,subjects)
    root.mainloop()