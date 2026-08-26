import pygame
import random
import math
import time
import sys
from pygame.constants import K_UP
def laser():
    laser = pygame.draw.line(screen,"blue3",(300,100),(300,500000),width =30)

def omega_flowey():
    global floweyflower
    floweyflower = pygame.image.load("undertale/undrte.png")
    floweyflower = pygame.transform.scale(floweyflower,(100,100))
    floweyflower.set_colorkey("white")
pygame.init()
WIDTH = 598
HEIGHT = 598
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Undertale")
clock = pygame.time.Clock()
heartimg = pygame.image.load("undertale/undertale.png")
heartimg = pygame.transform.scale(heartimg,(100,100))
heartimg.set_colorkey("white")
posx = 300
posy = 370
speed = 15
run = True
while run:
    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            run = False


        mouse_x, mouse_y = pygame.mouse.get_pos()

        dx = mouse_x - posx
        dy = mouse_y - posy
        distance = math.sqrt(dx * dx + dy * dy)
        angle = math.degrees(math.atan2(-dy, dx))

        if distance > speed:
            posx += (dx / distance) * speed
            posy += (dy / distance) * speed

        rotated_heart = pygame.transform.rotate(heartimg, angle)
        rot_rect = rotated_heart.get_rect(center=(posx, posy))
    screen.fill((0,0,0))
    screen.blit(heartimg,(posx,posy))
    granvst = (50,270)
    granvnd = (550,270)

    laser()
    if omega_flowey:
        floweyflower = pygame.image.load("undertale/undrte.png")
        floweyflower = pygame.transform.scale(floweyflower,(600,350))
        floweyflower.set_colorkey("white")

        desdd = WIDTH // 2 - 75
        screen.blit(floweyflower,(0,0))

    x1,y1 = 100,100
    x2,y2 = 200,100

    dx = 4
    dy = 3

    x1 += dx
    x2 += dx
    y1 += dy
    y2 += dy

    pygame.display.flip()
    clock.tick(60)


pygame.quit()
