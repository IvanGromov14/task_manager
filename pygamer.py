from tkinter import Tk,Label,Button,Canvas
import tkinter as tk
import time
root = tk.Tk()
WIDTH = 600
HEIGHT = 600
root.geometry(f"{WIDTH}x{HEIGHT}")
root.title("Undertale")
root.resizable(False,False)
root["bg"] = "black"
canvas = tk.Canvas(root,width=600,height = 400,bg = "black")
canvas.pack()
img = tk.PhotoImage(file="undertale/papik.png")
image_id = canvas.create_image(50, 50, anchor="nw", image=img)



run = True
while run:
    root.update()
    root.update_idletasks()
    time.sleep(0.01)
