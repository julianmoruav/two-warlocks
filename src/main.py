#!/usr/bin/python3

from game.level import *
from objects.character import *
from objects.wall import Wall
from objects.door import Door
from objects.item import *
from objects.floor import Floor
from objects.life import Life

import pygame as pg
from pygame.locals import *
import sys

def main():
    # Window initialization:
    pg.init()
    size = (width, height) = (800, 600)
    screen = pg.display.set_mode(size, pg.SCALED)
    pg.display.set_caption('Two Warlocks')
    background = pg.Surface(screen.get_size())
    background = background.convert()
    background.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    # Level initialization
    level = Level()
    level.print_current_map()

    # Player initialization
    moving_sprites = level.sprite_groups["characters"]
    player1 = level.instances["characters"][0]
    player2 = level.instances["characters"][1]

    # Map:
    land = level.sprite_groups["land"]

    # Objects:
    objects = level.sprite_groups["objects"]

    # update the whole screen
    pg.display.update(screen)

    # Main game loop:
    while True:
        for event in pg.event.get():
            if event.type == QUIT:
                pg.quit()
                sys.exit()
            elif (event.type == pg.KEYDOWN):
                # player1
                if event.key == K_a:
                    player1.move('left')
                elif event.key == K_d:
                    player1.move('right')
                elif event.key == K_w:
                    player1.move('up')
                elif event.key == K_s:
                    player1.move('down')
                # player2
                if event.key == K_LEFT:
                    player2.move('left')
                elif event.key == K_RIGHT:
                    player2.move('right')
                elif event.key == K_UP:
                    player2.move('up')
                elif event.key == K_DOWN:
                    player2.move('down')
                # next level
                elif event.key == K_RETURN:
                    level.next_level()
                    moving_sprites = level.sprite_groups["characters"]
                    player1 = level.instances["characters"][0]
                    player2 = level.instances["characters"][1]
                    land = level.sprite_groups["land"]
                    objects = level.sprite_groups["objects"]

        # Drawing
        screen.blit(background, (0, 0))
        land.update()
        land.draw(screen)
        objects.update()
        objects.draw(screen)
        moving_sprites.update()
        moving_sprites.draw(screen)
        pg.display.flip()
        pg.time.delay(75)

if __name__ == '__main__':
    main()