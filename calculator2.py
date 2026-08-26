from copyreg import add_extension
from sys import _current_exceptions
from tkinter import Tk,Label,Button,Frame
import math
class Calculator:
    def __init__(self):
        self.root = Tk()
        self.root.geometry("375x667")
        self.root.title("Калькулятор")
        self.displayframe = self.create_display_frame()
        self.buttonsframe = self.create_buttons_frame()
        self.current_exspression = "0"
        self.total_exspression = "0"
        self.total_label,self.label = self.create_display_labels()
        self.create_digit_buttons()
        self.create_operators()
        self.buttonsframe.rowconfigure(0,weight=1)
        self.button = Button(self.root,text = "C",font = ("Arial",16,"bold"),bg = "white",fg = "black")
        for x in range(1,5):
            self.buttonsframe.rowconfigure(x,weight = 1)
            self.buttonsframe.columnconfigure(x,weight=1)
    def clear(self):
        self.total_exspression = "0"
        self.current_exspression = "0"
        self.update_label()
        self.update_total_label()

    def evalute(self):
        self.total_exspression  += self.current_exspression
        self.update_total_label()
        self.current_exspression = str(eval(self.total_exspression))
        self.total_exspression = ""
        self.update_label()
    def create_operators(self):
        operations = {"/": "\u00F7", "*": "\u00D7", "-": "-", "+": "+"}
        i = 0
        for operation,simvol in operations.items():
            btn = Button(self.buttonsframe,text = simvol,bg = "white",fg = "black",font = ("Arial",24,"bold"),borderwidth=0,command = lambda x = operation: self.add_operator(x))
            btn.grid(row = i
                ,column = 4,sticky = "NSEW")
    def add_operator(self,operator):
        if self.total_exspression == "0":
            self.total_exspression = ""
        self.current_exspression += operator
        self.total_exspression += self.current_exspression
        self.current_exspression = "0"
        self.update_total_label()
        self.update_label()
    def update_total_label(self):
        self.total_label.config(text = self.total_exspression)
    def update_label(self):
        self.label.config(text = self.current_exspression[:11])
    def add_exspression(self,value):
        if self.current_exspression == "0":
            self.current_exspression = ""
        self.current_exspression += str(value)
        self.update_label()
    def square(self):
        if "." in self.current_exspression:
            self.value = float(self.current_exspression)
        else:
            self.value = int(self.current_exspression)
        self.faluw = self.value * self.value
        self.total_exspression = f"{self.faluw}"
        self.current_exspression = "0"
        self.update_label()
        self.update_total_label()
    def coren(self):
        self.value
    def create_digit_buttons(self):
        digit = {
            7:(1,1),8:(1,2),9:(1,3),
            4:(2,1),5:(2,2),6:(2,3),
            1:(3,1),2:(3,2),3:(3,3),
                0:(4,2),".":(4,1)
        }
        btn3 = Button(self.buttonsframe,text = "C",font = ("Arial",16,"bold"),bg = "white",fg = "black",borderwidth = 0,command = self.clear)
        btn3.grid(row = 0,column = 1,sticky = "NSEW",)
        btn4 = Button(self.buttonsframe,text = "=",font = ("Arial",16,"bold"),bg = "white",fg = "black",borderwidth = 0,command = self.evalute)
        btn4.grid(row = 4,column = 3,columnspan= 2,sticky = "NSEW",)
        btn5= Button(self.buttonsframe,text = "x²",font = ("Arial",16,"bold"),bg = "white",fg = "black",borderwidth = 0,command = self.square)
        btn5.grid(row = 0,column = 2,sticky = "NSEW",)
        btn6= Button(self.buttonsframe,text = "\u221ax",font = ("Arial",16,"bold"),bg = "white",fg = "black",borderwidth = 0,)
        btn6.grid(row = 0,column = 3,sticky = "NSEW",)
        for digit,grid_value in digit.items():
            btn = Button(self.buttonsframe,text = str(digit),bg = "white",fg = "black",font = ("Arial",24,"bold"),borderwidth = 0,command = lambda x = digit:  self.add_exspression(x))
            btn.grid(row = grid_value[0],column = grid_value[1],sticky = "NSEW")

    def run(self):
        self.root.mainloop()
    def create_display_frame(self):
        frame = Frame(self.root,height = 100,bg = "lightgray")
        frame.pack(expand = True,fill = "both")
        return frame
    def create_buttons_frame(self):
        frame1 = Frame(self.root)
        frame1.pack(expand = True,fill="both")
        return frame1
    def create_display_labels(self):
        total_lbl = Label(self.displayframe,text = self.total_exspression,anchor = "e",bg = "lightgray",fg = "black",padx = 24,font = ("Arial",16))
        total_lbl.pack(expand = True,fill = "both")
        label = Label(self.displayframe,text = self.total_exspression,anchor = "e",bg = "lightgray",fg = "black",padx = 24,font = ("Arial",40,"bold"))
        label.pack(expand = True,fill = "both")
        return total_lbl,label
obj = Calculator()
obj.run()
