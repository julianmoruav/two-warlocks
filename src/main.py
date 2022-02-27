#!/usr/bin/python3

from objects.character import *
from objects.wall import Wall
from objects.door import Door
from objects.item import *
from objects.floor import Floor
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
    alice = Alice(100, 100)
    bob = Bob(10, 10)
    zombie = Zombie(200, 200)
    moving_sprites = pg.sprite.Group()
    moving_sprites.add([alice, bob, zombie])

    # Map:
    w1 = Wall(20, 20, is_visible=True)
    w2 = Wall(25, 25, is_visible=False)
    d1 = Door(400, 400, is_locked=True)
    d2 = Door(300, 300, is_locked=False)
    f1 = Floor(10, 150)
    f2 = Floor(50, 150)
    f3 = Floor(90, 150)
    f4 = Floor(130, 150)
    f5 = Floor(170, 150)
    f6 = Floor(210, 150)
    land = pg.sprite.Group()
    land.add([w1, w2, d1, d2, f1, f2, f3, f4, f5, f6])

    # Objects:
    k = Key(f1)
    c3 = Coin(3, f2)
    c5 = Coin(5, f3)
    t1 = Trapdoor(f4)
    t2 = Trapdoor(f5)
    b = Button([t1, t2], f6)
    b.press()
    objects = pg.sprite.Group()
    objects.add([k, c3, c5, t1, t2])

    # update the whole screen
    pg.display.update(screen)

    # Main game loop:
    while True:
        for event in pg.event.get():
            if event.type == QUIT:
                pg.quit()
                sys.exit()
            elif (event.type == pg.KEYDOWN):
                # Alice
                if event.key == K_a:
                    move_character(screen, alice, "left")
                elif event.key == K_d:
                    move_character(screen, alice, "right")
                elif event.key == K_w:
                    move_character(screen, alice, "up")
                elif event.key == K_s:
                    move_character(screen, alice, "down")        
                # Bob
                if event.key == K_LEFT:
                    move_character(screen, bob, "left")
                elif event.key == K_RIGHT:
                    move_character(screen, bob, "right")
                elif event.key == K_UP:
                    move_character(screen, bob, "up")
                elif event.key == K_DOWN:
                    move_character(screen, bob, "down")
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
                
def move_character(screen, character, direction):
    character.move(direction)
    pg.display.update(screen)


if __name__ == '__main__':
    main()