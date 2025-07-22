
import pygame, sys
from player import Player
import obstacle
from allien import Alien



class Game():
    #Player Setup
    def __init__(self):
        player_sprite = Player(((sc_width/2),sc_height),sc_width,5)
        self.player = pygame.sprite.GroupSingle(player_sprite)

        #obstacle setup
        self.shape = obstacle.shape
        self.block_size = 6
        self.blocks= pygame.sprite.Group()
        self.obstacle_amount = 4
        self.obstacle_x_position = [num * (sc_width/self.obstacle_amount) for num in range(self.obstacle_amount)]
        self.create_multiple_obstacle(*self.obstacle_x_position,x_start= sc_width/15,y_start=480)


        #Alien Setup
        self.aliens = pygame.sprite.Group()
        self.alien_setup(rows=6,cols=8)


    def create_obstacle(self,x_start, y_start,offset_x ):
        for row_ind, row in enumerate(self.shape):
            for col_ind, col in enumerate(row):
                if col == "x":
                    x = x_start + col_ind * self.block_size + offset_x
                    y = y_start + row_ind * self.block_size
                    block = obstacle.Block(self.block_size,(241,79,80),x,y)
                    self.blocks.add(block)

    def create_multiple_obstacle(self,*offset,x_start, y_start):
        for offset_x in offset:
            self.create_obstacle(x_start,y_start,offset_x)

    def alien_setup(self,rows, cols,x_dist = 60, y_dist = 40,x_offset = 70 ,y_offset = 100 ):
        for row_ind,row in enumerate(range(rows)):
            for col_ind,col in enumerate(range(cols)):
                x = col_ind * x_dist + x_offset
                y = row_ind * y_dist + y_offset
                alien_sprite = Alien(x,y)
                self.aliens.add(alien_sprite)




    # update all alien groups
    # draw all alien group
    def run(self):
        self.player.update()
        self.player.sprite.lasers.draw(screen)
        self.player.draw(screen)
        self.blocks.draw(screen)
        self.aliens.draw(screen)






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