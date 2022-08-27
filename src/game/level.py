from objects.character import *
from objects.wall import Wall
from objects.door import Door
from objects.item import *
from objects.floor import Floor
from objects.life import Life

import pygame as pg
from pygame.locals import *
import sys

class Level:
    """ Class for building and manipulating the level """

    def __init__(self):
        self.current_level = self.read_current_level()
        self.level_file = f"game/levels/{self.current_level}/level.txt"
        self.buttons_dir = f"game/levels/{self.current_level}/buttons"
        self.symbol_matrix = self.parse_level(self.level_file)
        self.size_unit = 32
        self.land = pg.sprite.Group()
        self.objects = pg.sprite.Group()
        self.characters = pg.sprite.Group()
        self.instances = self.create_and_group_instances()
        
    def read_current_level(self):
        file_handler = open("game/levels/current_level.txt", "r")
        line = file_handler.readline().strip()
        file_handler.close()
        return int(line)

    def parse_level(self, level_file: str):
        matrix = []
        file_handler = open(level_file, 'r')
        for line in file_handler:
            matrix.append(line.split())
        return matrix

    def print_symbol_matrix(self):
        for line in self.symbol_matrix:
            print(" ".join(line))

    def create_and_group_instances(self):
        land = []
        objects = []
        characters = []
        x_pixel = 100
        y_pixel = 100
        for line in self.symbol_matrix:
            for symbol in line:
                if   symbol == "X":  land.append(Wall(x_pixel, y_pixel, False))
                elif symbol == "W":  land.append(Wall(x_pixel, y_pixel, True))
                elif symbol == "O":  land.append(Door(x_pixel, y_pixel, False))
                elif symbol == "L":  land.append(Door(x_pixel, y_pixel, True))

                elif symbol == "A":
                    land.append(Floor(x_pixel, y_pixel))  
                    characters.append(Alice(x_pixel, y_pixel))
                elif symbol == "B":
                    land.append(Floor(x_pixel, y_pixel))  
                    characters.append(Bob(x_pixel, y_pixel))
                elif symbol == "3":
                    f = Floor(x_pixel, y_pixel)
                    land.append(f)
                    objects.append(Coin(3, f))
                elif symbol == "5":  
                    f = Floor(x_pixel, y_pixel)
                    land.append(f)
                    objects.append(Coin(5, f))
                elif symbol == "K":
                    f = Floor(x_pixel, y_pixel)
                    land.append(f)
                    objects.append(Key(f))
                else: 
                    land.append(Floor(x_pixel, y_pixel))                
                x_pixel += self.size_unit
            x_pixel = 100
            y_pixel += self.size_unit
        self.land.add(land)
        self.objects.add(objects)
        self.characters.add(characters)
        return {"land":land, "objects": objects, "characters": characters}