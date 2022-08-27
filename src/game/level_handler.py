from objects.character import *
from objects.wall import Wall
from objects.door import Door
from objects.item import *
from objects.floor import Floor
from objects.life import Life

import json
import pygame as pg
from pygame.locals import *
import sys

class LevelHandler:
    """ Class for building and manipulating the level """

    def __init__(self):
        self.levels = self.parse_levels("game/levels.json")
        self.current_level = self.read_current_level()
        self.size_unit = 32
        self.instances = self.create_instances()
        self.sprite_groups = self.create_sprite_groups()
        
    def read_current_level(self):
        file_handler = open("game/current_level.txt", "r")
        line = file_handler.readline().strip()
        file_handler.close()
        return line

    def parse_levels(self, levels_file):
        file_handler = open(levels_file, 'r')
        levels = json.load(file_handler)
        file_handler.close()
        return levels

    def print_current_map(self):
        for line in self.levels[self.current_level]["map"]:
            print(" ".join(line))

    def create_instances(self):
        land = []
        objects = []
        characters = []
        x_pixel = 100
        y_pixel = 100
        for line in self.levels[self.current_level]["map"]:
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
        return {"land":land, "objects": objects, "characters": characters}

    def create_sprite_groups(self):
        # Create groups
        land = pg.sprite.Group()
        objects = pg.sprite.Group()
        characters = pg.sprite.Group()

        # Add instances to the groups
        land.add(self.instances["land"])
        objects.add(self.instances["objects"])
        characters.add(self.instances["characters"])

        # Collect them in a dict and return
        return {"land":land, "objects": objects, "characters": characters}

    def next_level(self):
        # Update current level
        file_handler = open("game/current_level.txt", "w")
        next_level = int(self.current_level) + 1
        self.current_level = str(next_level)
        file_handler.write(self.current_level)

        # Cleanup
        for key in self.sprite_groups:
            self.sprite_groups[key].empty()

        # Update instances and groups
        self.instances = self.create_instances()
        self.sprite_groups = self.create_sprite_groups()