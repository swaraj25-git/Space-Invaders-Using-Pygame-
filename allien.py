
import pygame

class Alien(pygame.sprite.Sprite):
    def __init__(self,x,y   ):
        super().__init__()
        file_path = './images/alien1.png'
        self.image = pygame.image.load(file_path).convert_alpha()
        self.rect = self.image.get_rect(topleft = (x,y))


    def update(self,direction):
        self.rect.x += direction

