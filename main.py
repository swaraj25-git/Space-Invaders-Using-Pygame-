
import pygame, sys


"""Player requirements:
1. show image of player
2. move the payer
3. constrain palyer to window
4. shoot a laser+ recharge"""




class Game():
    def __init__(self):
        pass

    # update all alien groups
    # draw all alien group
    def run(self):

        pass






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