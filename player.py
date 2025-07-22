
import pygame


"""Player requirements:
1. show image of player
2. move the payer
3. constrain palyer to window
4. shoot a laser+ recharge"""

class Player(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        self.image = pygame.image.load('./images/rocket1.png').convert_alpha() #
        self.rect = self.image.get_rect(midbottom= pos)
        self.speed = 5


    def get_input(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_RIGHT]:
            self.rect.x+= self.speed
        elif keys[pygame.K_LEFT]:
            self.rect.x-= self.speed

    def update(self):
        self.get_input()





