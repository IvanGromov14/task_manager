import time
from tkinter import Button, Canvas, Label, Tk

from playsound import playsound

versiom = "3.3.0"


class Player:
    def __init__(self):
        self.id = None
        self.y = 0
        self.speed = 3
        self.key_up = None
        self.key_down = None

    def move(self, event):
        if event.keysym == self.key_up:
            self.y = -self.speed
        elif event.keysym == self.key_down:
            self.y = self.speed

    def stop(self, event):
        if event.keysym in (self.key_up, self.key_down):
            self.y = 0

    def draw(self):
        _, y, _, y1 = canvas.coords(self.id)
        if y <= 0:
            self.y = 0
            canvas.move(self.id, 0, 1)
            return
        elif y1 >= HEIGHT:
            self.y = 0
            canvas.move(self.id, 0, -1)
            return
        else:
            canvas.move(self.id, 0, self.y)


class Player1(Player):
    def __init__(self):
        super().__init__()
        self.id = canvas.create_rectangle(10, 10, 20, 90, fill="red")
        self.key_up = "w"
        self.key_down = "s"


class Ball:
    def __init__(self):
        self.ball = canvas.create_oval(30, 30, 50, 50, fill="white")
        self.x = 2
        self.y = 1

    def draw(self):
        canvas.move(self.ball, self.x, self.y)
        self.check_coliziy()

    def loose(self):
        self.coords = canvas.coords(self.ball)
        if self.coords[2] > WIDTH or self.coords[0] < 0:
            return True
        else:
            return False

    def check_coliziy(self):
        global score
        self.coords = canvas.coords(self.ball)
        if self.coords[3] >= HEIGHT or self.coords[1] <= 0:
            self.y = -self.y
            playsound("pong2.mp3", block=False)
        x1, y1, x2, y2 = canvas.coords(raketka.id)
        ofset = 25
        if (
            self.coords[3] <= y2 + ofset
            and self.coords[1] >= y1 - ofset
            and self.coords[0] <= x2
        ):
            self.x = -self.x
            score += 1
            canvas.itemconfig(scoreGUI, text=f"Счет:{score}")
            playsound("pong.mp3", block=False)
        x1, y1, x2, y2 = canvas.coords(raketka2.id)
        if (
            self.coords[3] <= y2 + ofset
            and self.coords[1] >= y1 - ofset
            and self.coords[2] >= x1
        ):
            self.x = -self.x
            score += 1
            canvas.itemconfig(scoreGUI, text=f"Счет:{score}")
            playsound("pong.mp3", block=False)

            canvas.itemconfig(scoreGUI, text=f"Счет:{score}")
            playsound("pong.mp3", block=False)


class Player2(Player):
    def __init__(self):
        super().__init__()
        self.id = canvas.create_rectangle(580, 10, 590, 90, fill="blue")
        self.key_up = "Up"
        self.key_down = "Down"


def save_record():
    with open("record.txt", "r+") as file:
        old_record = file.readline()
        old_record = int(old_record)
        if score > old_record:
            file.truncate(False)
            file.seek(False)
            file.write(f"{score}")


def read_record():
    file = open("record.txt", "r+")
    record = file.readline()
    if record == "":
        file.write("0")
        record = 0
    else:
        record = int(record)

        file.close()
    return record


root = Tk()
WIDTH = 600
HEIGHT = 400
root.geometry(f"{WIDTH}x{HEIGHT}")
root.title("Ping-Pongs.GAME IVAN STUDIO")
root["bg"] = "black"

record = read_record()
score = 0


def on_close():
    save_record()
    root.destroy()


def start():
    btn.destroy()
    global sostoyanie
    sostoyanie = "game"


canvas = Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas = Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
canvas.pack()
canvas.create_text(
    390, 40, text=f"Рекорд:{record}", fill="white", font=("Consolas", 20)
)
scoreGUI = canvas.create_text(
    390, 20, text=f"Счет:{score}", fill="white", font=("Consolas", 20)
)
ball = Ball()
raketka = Player1()
raketka2 = Player2()
btn = Button(root, text="Play", font=("Consolas", 24), command=start)
btn.pack()
btn.place(x=220, y=180)
root.bind_all("<KeyPress>", raketka.move)
root.bind_all("<KeyPress>", raketka2.move, add="+")
root.bind_all("<KeyRelease>", raketka.stop)
root.bind_all("<KeyRelease>", raketka2.stop, add="+")
sostoyanie = "menu"
time_to_end = 0
try:
    while True:
        root.update()
        root.update_idletasks()
        if sostoyanie == "loose":
            label = Label(root, text="Вы проиграли", font=("Consolas", 20), bg="white")
            label.place(x=180, y=200)
            if time.time() - time_to_end >= 3:
                save_record()
                root.destroy()
        if sostoyanie == "game":
            raketka.draw()
            raketka2.draw()
            ball.draw()
            if ball.loose():
                time_to_end = time.time()
                sostoyanie = "loose"

        time.sleep(0.01)
except Exception as e:
    on_close()
