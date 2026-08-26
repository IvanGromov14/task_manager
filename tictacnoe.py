import random as rand
import time
import pygame
from pygame.locals import MOUSEBUTTONDOWN
import menu2
def drawsim():
    ofset = 20
    for y in range(3):
        for x in range(3):
            if field[y][x] == "x":
                pygame.draw.line(screen,"red",(x*200 + ofset,y*200 + ofset),(x*200+200-ofset,y*200+200-ofset),3)
                pygame.draw.line(screen,"red",(x*200 +200-ofset,y*200 + ofset),(x*200+ofset,y*200+200-ofset),3)
            elif field[y][x] == "o":
                pygame.draw.circle(screen,"blue",(x * 200 + 100,y *200 + 100),80,3)
def compstep():
    if free_coords:
        x,y = rand.choice(free_coords)
        field[y][x] = compsi
        free_coords.remove((x,y))
def restart():
    global free_coords,field,isactive
    free_coords = [(0,0),(0,1),(0,2),(1,0),(1,1),(1,2),(2,0),(2,1),(2,2)]
    isactive = True
    field = [
            ["","",""],
            ["","",""],
            ["","",""]
    ]
    disable()
def tutsimvol(x,y):
    if field[y // 200][x // 200] == "":
        field[y // 200][x // 200] = playersi
        free_coords.remove((x // 200,y // 200))
        return True
    return False
def set_side(_,side):
    global playersi,compsi
    if side == True:
        playersi = "x"
        compsi = "o"
    else:
        playersi = "o"
        compsi = "x"
def disable():
    global state
    state = "game"
    menu.disable()
def drawin(win):
    for x,y in win:
        pygame.draw.rect(screen,"green",(x * 200,y *200,200,200))
def wincheck():
    win = None
    for side in "xo":
        for row in field:

            if row.count(side) == 3:
                index = field.index(row)
                win = ((0,index),(1,index),(2,index))
                break
        for column in range(3):

            i = (field[0][column],field[1][column],field[2][column])
            if i.count(side) == 3:
                win = ((column,0),(column,1),(column,2))
                break
        if (field[0][0], field[1][1],field[2][2]).count(side) == 3:
            win = ((0,0),(1,1),(2,2))
        if (field[0][2], field[1][1],field[2][0]).count(side) == 3:
            win = ((0,2),(1,1),(2,0))
        if win is not None:

            if side == playersi:
                return (win,True)
            if side == compsi:
                print(win)
                return (win,False)
    return (None,False)

def wincomp():
    if field[0][0] == "o" and field[1][0] == "o" and field[2][0] == "o":
        pygame.display.set_caption("Победа компьютера")
    elif field[0][1] == "o" and field[1][1] == "o" and field[2][1] == "o":
        pygame.display.set_caption("Победа компьютера")
    elif field[0][2] == "o" and field[1][2] == "o" and field[2][2] == "o":
        pygame.display.set_caption("Победа компьютера")
    elif field[0][0] == "o" and field[0][1] == "o" and field[0][2] == "o":
        pygame.display.set_caption("Победа компьютера")
    elif field[1][0] == "o" and field[1][1] == "o" and field[1][2] == "o":
        pygame.display.set_caption("Победа компьютера")
    elif field[2][0] == "o" and field[2][1] == "o" and field[2][2] == "o":
        pygame.display.set_caption("Победа компьютера")
def windiagonal():
    if field[0][0] == "x" and field[1][1]== "x" and field[2][2] == "x":
        pygame.display.set_caption("Победа игрока")
    elif field[0][2] == "x" and field[1][1] == "x" and field[2][0] == "x":
        pygame.display.set_caption("Победа игрока")
    elif field[0][0] == "o" and field[1][1] == "o" and field[2][2] == "o":
        pygame.display.set_caption("Победа компьютера")
    elif field[0][2] == "o" and field[1][1] == "o" and field[2][0] == "o":
        pygame.display.set_caption("Победа компьютера")
def drawgr():
    color = "#000000"
    pygame.draw.line(screen,color,(0,200),(600,200),5)
    pygame.draw.line(screen,color,(0,400),(600,400),5)
    pygame.draw.line(screen,color,(200,0),(200,600),5)
    pygame.draw.line(screen,color,(400,0),(400,600),5)
pygame.init()
WIDTH = 600
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
menu = menu2.Menu(screen)
menu.add.button("Играть",disable)
menu.add.button("restart",restart)
menu.add.selector("Сторона:",[("х",True),("o" ,False)],onchange=set_side)
menu.add.button("Выход",exit)
playersi = "x"
compsi = "o"
state = "menu"
free_coords = [(0,0),(0,1),(0,2),(1,0),(1,1),(1,2),(2,0),(2,1),(2,2)]
field = [
        ["","",""],
        ["","",""],
        ["","",""]
]
run = True
isactive = True
while run:
    events = pygame.event.get()

    for event in events:
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                menu.enable()
                state = "menu"
        if event.type == pygame.MOUSEBUTTONDOWN and state == "game":
            pos = pygame.mouse.get_pos()
            if isactive:
                if tutsimvol(*pos):
                    compstep()


    screen.fill("white")

    #windiagonal()
    #wincomp()
    coors,winner = wincheck()
    if coors is not None:
        drawin(coors)
        if winner:
            pygame.display.set_caption("Победа игрока")
        else:
            pygame.display.set_caption("Победа компьютера")
        isactive = False
    drawgr()
    drawsim()

    menu.flip(events)
    pygame.display.flip()
    clock.tick(100)

pygame.quit()
