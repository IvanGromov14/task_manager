import pygame
from pygame.cursors import ball
import menuk
import math

WIDTH = 600
HEIGHT = 600
FPS = 10
pygame.init()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
menu = menuk.Menu(screen)


class Ball:
    def __init__(self,FPS):
        self.x = HEIGHT // 2
        self.y = WIDTH // 2 - 75
        self.speed = FPS
    def ball(self):
        pygame.draw.circle(screen,"red",(self.x,self.y),10,)
class Raketka:
    def __init__(self,FPS):
        self.y = WIDTH // 2 - 115
        self.x = HEIGHT // 2
        self.speed1 = FPS
    def raketka(self):
        pygame.draw.rect(screen,"black",(self.x,self.y,2,5))
obj = Raketka(FPS)
obj1 = Ball(FPS)
run = True
while run:

    events = pygame.event.get()
    for event in events:
        if event.type == pygame.QUIT:
            run = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                obj.x -= obj.speed1
            elif event.key == pygame.K_RIGHT:
                obj.x += obj.speed1



pygame.quit()
