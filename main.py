
import pygame, sys
from player import Player




class Game():
    def __init__(self):
        player_sprite = Player(((sc_width/2),sc_height),sc_width,5)
        self.player = pygame.sprite.GroupSingle(player_sprite)




    # update all alien groups
    # draw all alien group
    def run(self):
        self.player.update()
        self.player.sprite.lasers.draw(screen)
        self.player.draw(screen)






if __name__=="__main__":
    pygame.init()
    sc_width = 600
    sc_height = 600
    screen = pygame.display.set_mode((sc_width,sc_height))
    clock = pygame.time.Clock()
    game = Game()

    while True:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()

        screen.fill((30,30,30))
        game.run()


        pygame.display.flip()
        clock.tick(60)