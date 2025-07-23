
import pygame, sys
from player import Player
import obstacle
from allien import Alien,Extra
from random import choice,randint
from laser import Laser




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
        self.alien_lasers = pygame.sprite.Group()
        self.alien_setup(rows=6,cols=8)
        self.alien_direction = 1


        self.extra = pygame.sprite.GroupSingle()
        self.extra_spawn_time = randint(40,80)

        #halth and score sys
        self.lives  = 3
        self.live_sur = pygame.image.load('./images/rocket1.png').convert_alpha()
        self.live_x_start_pos = sc_width - (self.live_sur.get_size()[0] * 2 +20)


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

    def alien_position_checker(self):
        all_aliens = self.aliens.sprites()
        for alien in all_aliens:
            if alien.rect.right >= sc_width:
                self.alien_direction = -1
                self.alien_move_down(2)
            elif alien.rect.left <=0:
                self.alien_direction = 1
                self.alien_move_down(2)

    def alien_move_down(self,distance):
        if self.aliens:
            for alien in self.aliens.sprites():
                alien.rect.y += distance

    def alien_shoot(self):
        if self.aliens.sprites():
            random_alien = choice(self.aliens.sprites())
            laser_sprite = Laser(random_alien.rect.center,6,sc_height)
            self.alien_lasers.add(laser_sprite)

    def extra_alien_timer(self):
        self.extra_spawn_time -=1
        if self.extra_spawn_time<=0:
            self.extra.add(Extra(choice(['right','left']),sc_width))
            self.extra_spawn_time = randint(400,800)

    def collision_check(self):

        #player collision
        if self.player.sprite.lasers:
            for laser in self.player.sprite.lasers:

                if pygame.sprite.spritecollide(laser,self.blocks,True):
                    laser.kill()

                if pygame.sprite.spritecollide(laser,self.aliens,True):
                    laser.kill()

                if pygame.sprite.spritecollide(laser,self.extra,True):
                    laser.kill()


        #alien lasers
        if self.alien_lasers:
            for laser in self.alien_lasers:

                if pygame.sprite.spritecollide(laser,self.blocks,True):
                    laser.kill()

                if pygame.sprite.spritecollide(laser,self.player,False):
                    laser.kill()
                    self.lives -=1
                    if self.lives <= 0:
                        pygame.quit()
                        sys.exit()
        #aliens
        if self.aliens:
            for alien in self.aliens:
                pygame.sprite.spritecollide(alien,self.blocks,True)
                if pygame.sprite.spritecollide(alien,self.player,False):
                    pygame.quit()
                    sys.exit()

    def display_lives(self):
        for live in range(self.lives - 1):
            x = self.live_x_start_pos + (live  * self.live_sur.get_size()[0] + 10)
            screen.blit(self.live_sur,(x,8))





    # update all alien groups
    # draw all alien group
    def run(self):
        self.player.update()
        self.aliens.update(self.alien_direction)
        self.alien_position_checker()
        self.alien_lasers.update()
        self.extra_alien_timer()
        self.extra.update()
        self.collision_check()
        self.display_lives()




        self.player.sprite.lasers.draw(screen)
        self.player.draw(screen)
        self.blocks.draw(screen)
        self.aliens.draw(screen)
        self.alien_lasers.draw(screen)
        self.extra.draw(screen)






if __name__=="__main__":
    pygame.init()
    sc_width = 600
    sc_height = 600
    screen = pygame.display.set_mode((sc_width,sc_height))
    clock = pygame.time.Clock()
    game = Game()

    ALIENLASER = pygame.USEREVENT +1
    pygame.time.set_timer(ALIENLASER,800)


    while True:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type ==ALIENLASER:
                game.alien_shoot()

        screen.fill((30,30,30))
        game.run()


        pygame.display.flip()
        clock.tick(60)