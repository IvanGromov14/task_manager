from logging import log
import os
import pygame
import menup
import random
pygame.init()
WIDTH = 800
HEIGHT = 600
FPS = 5
def create_mes(mes,font,color,x,y,size):
    fontstyle = pygame.font.SysFont(font,size)
    mes = fontstyle.render(mes,True,color)
    screen.blit(mes,[x,y])

def eatingcheck():
    global eat
    arg1 = foodx - snakeb <= posX <= foodx + snakeb
    arg2 = foody - snakeb <= posY <= foody + snakeb
    if arg1 and arg2:
        eat.play(0)
        return True
    else:
        return False
def drawhead():
    if snakedir is None:
        img = headimg["u"]
    else:
        img = headimg[snakedir]
    screen.blit(img,(snakeli[-1][0],snakeli[-1][1]))
def save_record():
    with open("shake.txt", "r+") as file:
        old_record = file.readline()
        old_record = int(old_record)
        if logfh - 1 > old_record:
            file.truncate(False)
            file.seek(False)
            file.write(f"{logfh - 1}")
def loose():
    global label_id,state,score,end
    score = logfh - 1
    try:
        label = menu.get_widget(label_id)
        label.set_title(f"Счет:{score}")
    except:
        label = menu.add.label(f"Счет:{score}")
        end.play(0)
        label_id = label.get_id()
        menu.move_widget_index(label,0)
    menu.set_title("ПРОИГРЫШ")
    play_btn.set_title("Играть снова")
    state = "menu"
    menu.enable()
    end.play(0)
    bg.stop()
    reset()
    save_record()
def reset():
    global logfh,posX,posY,foodx,foody,xchange,ychange,snakedir,food,record
    record = read_record()

    logfh = 1
    snakeli.clear()
    posX,posY = WIDTH // 2,HEIGHT // 2
    foodx = random.randint(0,WIDTH - snakeb)
    foody = random.randint(0,HEIGHT - snakeb)
    food = random.choice(fooods)
    xchange = 0
    ychange = 0
    snakedir = None
def drawtail():
    if snakeli[0][0] < snakeli[1][0]:
        dir = "l"
    elif snakeli[0][0] > snakeli[1][0]:
        dir = "r"
    elif snakeli[0][1] < snakeli[1][1]:
        dir = "d"
    else:
        dir = "u"
    tail = tailimg[dir]
    tail.set_colorkey('white')
    screen.blit(tail,snakeli[0])
def choose(diff):
    global FPS
    FPS = diff * 3
def read_record():
    file = open("shake.txt", "r+")
    record = file.readline()
    if record == "":
        file.write("0")
        record = 0
    else:
        record = int(record)

    file.close()
    return record
def disable():
    global state
    bg.play(-1)
    state = "game"
    menu.disable()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
menu = menup.Menu(screen)
play_btn = menu.add.button("Играть",disable)
menu.add.range_slider("Сложность",1,(1,2,3,4,5),onchange = choose)
menu.add.button("Выход",exit)
record = read_record()
logfh = 1
score1 = 0
bgimg = pygame.image.load("snake/img.png")
bgimg = pygame.transform.scale(bgimg,(WIDTH,HEIGHT))
bgrect = bgimg.get_rect()
snakeli = []
xchange = 0
ychange = 0
end = pygame.mixer.Sound("music/end.mp3")
eat = pygame.mixer.Sound("music/eat.mp3")
bg = pygame.mixer.Sound("music/bg.mp3")
bg.set_volume(0.3)
eat.set_volume(0.3)
end.set_volume(0.3)
posX = WIDTH / 2
posY = HEIGHT / 2
state = "menu"
fpsmenu = 100
speed = 30
snakeb = 30
fooods = []
for name in os.listdir("snake/food"):
    image = pygame.image.load(f"snake/food/{name}")
    image = pygame.transform.scale(image,(snakeb,snakeb))
    fooods.append(image)
headimg = {
    "r":pygame.transform.scale(pygame.image.load("snake/snake/HeadR.png"),(snakeb,snakeb)),
    "l":pygame.transform.scale(pygame.image.load("snake/snake/HeadL.png"),(snakeb,snakeb)),
    "u":pygame.transform.scale(pygame.image.load("snake/snake/HeadT.png"),(snakeb,snakeb)),
    "d":pygame.transform.scale(pygame.image.load("snake/snake/HeadB.png"),(snakeb,snakeb)),
}
bodyimg = pygame.transform.scale(pygame.image.load("snake/snake/body.png"),(snakeb,snakeb))
bodyimg.set_colorkey("white")
label_id = None
score = 0
tailimg = {
    "r":pygame.transform.scale(pygame.image.load("snake/snake/tailleft.png"),(snakeb,snakeb)),
    "l":pygame.transform.scale(pygame.image.load("snake/snake/tailright.png"),(snakeb,snakeb)),
    "u":pygame.transform.scale(pygame.image.load("snake/snake/tailup.png"),(snakeb,snakeb)),
    "d":pygame.transform.scale(pygame.image.load("snake/snake/taildown.png"),(snakeb,snakeb)),
}

snakedir = None
foodx = random.randint(0,WIDTH - snakeb)
foody = random.randint(0,HEIGHT - snakeb)
food = random.choice(fooods)
run = True
while run:

    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT and snakedir != "r":
                xchange = -speed
                ychange = 0
                snakedir = "l"
                #for i in range(1, int(n**0.5) + 1):
                    #if n % i != 0:
            elif event.key == pygame.K_RIGHT and snakedir != "l":
                xchange = speed
                ychange = 0
                snakedir = "r"
            elif event.key == pygame.K_DOWN and snakedir != "u":
                xchange = 0
                ychange = speed
                snakedir = "d"
            elif event.key == pygame.K_UP and snakedir != "d":
                xchange = 0
                ychange = -speed
                snakedir = "u"
            elif event.key == pygame.K_ESCAPE:
                menu.enable()
                bg.stop()
                state = "menu"
    #отрисовка
    if state == "game":
        if posX < 0 or posX > WIDTH - snakeb or posY < 0 or posY > HEIGHT - snakeb:
            loose()
    if state == "menu":
        clock.tick(fpsmenu)
    elif state == "game":
        clock.tick(FPS)
        screen.blit(bgimg,bgrect)
        create_mes(f"Счет:{logfh -1}","comic sans","white",15,15,25)
        create_mes(f"Рекорд:{record}","comic sans","white",15,40,25)
        if len(snakeli) > logfh:
            snakeli.pop(0)
        for s in snakeli[0:-1]:
            if s == snakeli[-1]:
                loose()
                break
        posX += xchange
        posY += ychange
        snakeli.append((posX,posY))
        drawhead()
        for x,y in snakeli[1:-1]:
            screen.blit(bodyimg,(x,y))
        screen.blit(food,(foodx,foody))
        if logfh >1:
            drawtail()

        if eatingcheck():
            foodx = random.randint(0,WIDTH - snakeb)
            foody = random.randint(0,HEIGHT - snakeb)
            food = random.choice(fooods)
            logfh +=1
    menu.flip(events)
    pygame.display.flip()


pygame.quit()
