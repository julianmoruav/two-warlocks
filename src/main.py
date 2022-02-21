#!/usr/bin/python3

from objects.character import *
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

    # Player initialization
    bob = Bob(10, 10)
    bob.update(screen)
    alice = Alice(100, 100)
    alice.update(screen)
    zombie = Zombie(200, 200)
    zombie.update(screen)
    # update the whole screen
    pg.display.update(screen)

    # Main game loop:
    while True:
        for event in pg.event.get():
            if event.type == QUIT:
                pg.quit()
                sys.exit()

if __name__ == '__main__':
    main()