#!/usr/bin/python3

import pygame as pg
from pygame.locals import *
import sys

def main():
    # Window initialization:
    pg.init()
    size = (width, height) = (800, 600)
    screen = pg.display.set_mode(size, pg.SCALED)
    screen.fill((0, 0, 0))
    pg.display.update(screen)

    # Main game loop:
    while True:
        for event in pg.event.get():
            if event.type == QUIT:
                pg.quit()
                sys.exit()

if __name__ == '__main__':
    main()