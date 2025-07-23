
import pygame

class Alien(pygame.sprite.Sprite):
    def __init__(self,x,y   ):
        super().__init__()
        file_path = './images/alien1.png'
        self.image = pygame.image.load(file_path).convert_alpha()
        self.rect = self.image.get_rect(topleft = (x,y))

        self.value = 100


    def update(self,direction):
        self.rect.x += direction


class Extra(pygame.sprite.Sprite):
    def __init__(self,side,sc_width):
        super().__init__()
        file_path = './images/extra.png'
        self.image = pygame.image.load(file_path) #convert_alpha?
        if side == 'right':
            x = sc_width + 50
            self.speed = -3
        else:
            x = -50
            self.speed = 3

        self.rect = self.image.get_rect(topleft = (x,80))

    def update(self):
        self.rect.x += self.speed