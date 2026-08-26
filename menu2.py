import pygame
import pygame_menu
class Menu(pygame_menu.Menu):
    def __init__(self,root,theme = pygame_menu.themes.THEME_BLUE):
        super().__init__("Крестики-Нолики",root.get_width(),root.get_height(),theme = theme)
        self.root = root
    def flip(self,events):
        if self.is_enabled():
            self.update(events)
        if self.is_enabled():
            self.draw(self.root)
