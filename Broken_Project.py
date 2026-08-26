from tkinter import Tk,Button,Label,Frame,Canvas
import random
import time

class PizzaApp:
    def __init__(self, root):
        self.root = root

        self.root.title("Пицца")
        self.root.geometry("800x600")

        self.sizes = ["Маленькая","Средняя","Большая"]


        self.order_label = Label(root, text="Ожидание...", font=("Arial", 18))
        self.order_label.pack()

        self.canvas = Canvas(root, width=800, height=300, bg="white")
        self.canvas.pack()

        self.btn_frame = Frame(root)
        self.btn_frame.pack()

        # ОШИБКА 4: У кнопок нет параметров command
        self.btn1 = Button(self.btn_frame, text="Добавить кетчуп").grid(row=0, column=0)
        self.btn2 = Button(self.btn_frame, text="Добавить песто").grid(row=0, column=1)
        self.btn3 = Button(self.btn_frame, text="Добавить сыр").grid(row=0, column=2)
        self.new_order()
        self.bake_btn = Button(root, text="В печь!", bg="orange",command = self.new_order).place(x = 300,y = 400)
        self.send_btn = Button(root,text = "Отправить",bg = "orange",command = self.send_to_oven).place(x = 400,y = 400)
        self.x = 0
        self.stop = 500
    def new_order(self):
        size = random.choice(self.sizes)
        self.order_label.config(text=f"Заказ: {size}")
        if size =="Маленькая":
            self.radius = 20
        elif size == "Средняя":
            self.radius = 60
        else:
            self.radius = 100
        self.canvas.create_oval(400 - self.radius,150 - self.radius,400 + self.radius,150+self.radius,fill = "beige",width = 2)

    def send_to_oven(self):

        while self.x <= self.stop:
            self.canvas.move("all", 10, 0,)
            time.sleep(0.03)
            self.x += 10
            self.root.update()



root = Tk()
app = PizzaApp(root)
root.mainloop()
