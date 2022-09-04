from game.globals import TILE_SIZE
from objects.wall import Wall
from objects.door import Door
from objects.life import Life
from objects.item import *
import pygame as pg

class Probe:
    """ Class for a probe meant to inspect the surroundings to anticipate collisions"""
    def __init__(self, pos, dimensions):
        super().__init__()
        self.image = None
        self.rect = pg.Rect(pos, dimensions)

# Helper function to get the first element of a list if there is one.
def first_of(l):
    if len(l) == 0:
        return None
    else:
        return l[0]

class Simulator:
    """ Class for handling all interactions between instances on the level"""

    def __init__(self, instances):
        self.set_instances(instances)
        self.life = Life(0, 0)

    def set_instances(self, instances):
        self.land = instances["land"]
        self.objects = instances["objects"]
        self.characters = instances["characters"]
        self.enemies = instances["enemies"]

    def unlock_door(self):
        for i in self.land:
            if type(i) == Door:
                i.unlock()

    def move_character(self, character, direction):
        anticipated_colliders = self.anticipate_colliders(character, direction)
        if self.is_move_legal(anticipated_colliders):
            character.move(direction)
            self.life.decrease_moves()

    def is_move_legal(self, colliders_dict):
        # check lives
        # if not self.life.is_alive():
        #     return False

        # character cannot go over other characters
        if colliders_dict["characters"] is not None:
            return False

        i = colliders_dict["land"]
        # character cannot go through walls
        if type(i) == Wall:
            return False

        # character cannot go through locked doors
        if type(i) == Door:
            return (not i.is_locked)

        # if none of the above then it is a legal move 
        return True

    def anticipate_colliders(self, character, direction):
        neighbors = character.get_neighbor_coords()
        dimensions = (TILE_SIZE/2, TILE_SIZE/2)
        probe = Probe(neighbors[direction], dimensions)

        # there is only one collision per category at most, so it is safe to use first_of
        l_collider = first_of(pg.sprite.spritecollide(probe, self.land, False))
        o_collider = first_of(pg.sprite.spritecollide(probe, self.objects, False))
        c_collider = first_of(pg.sprite.spritecollide(probe, self.characters, False))
        e_collider = first_of(pg.sprite.spritecollide(probe, self.enemies, False))

        return {"land": l_collider, "objects": o_collider, "characters": c_collider, "enemies": e_collider}

    def check_collisions(self):
        self.release_button()
        for character in self.characters:
            # get current collisions:
            colliders_dict = self.current_colliders(character)

            # check collision against door:
            if type(colliders_dict["land"]) == Door:
                if not colliders_dict["land"].is_locked:
                    # TODO: communicate win condition to game loop
                    print("You won!")
                    return

            # check collision against enemy:
            if colliders_dict["enemies"] is not None:
                character.die()
                return

            # check collision against other objects
            obj = colliders_dict["objects"]
            if type(obj) == Button:
                obj.press()

            if type(obj) == Key:
                self.unlock_door()
                obj.kill()
                self.objects.remove(obj)

            if type(obj) == Coin:
                self.life.lives = obj.value
                obj.kill()
                self.objects.remove(obj)

            if type(obj) == Trapdoor:
                if obj.is_active:
                    character.die()

    def current_colliders(self, character):
        l_collider = first_of(pg.sprite.spritecollide(character, self.land, False))
        o_collider = first_of(pg.sprite.spritecollide(character, self.objects, False))
        e_collider = first_of(pg.sprite.spritecollide(character, self.enemies, False))
        return {"land": l_collider, "objects": o_collider, "enemies": e_collider}
    
    def release_button(self):
        for obj in self.objects:
            if type(obj) == Button:
                pressed_button = first_of(pg.sprite.spritecollide(obj, self.characters, False))
                if pressed_button == None:
                    obj.release()

    def check_lives(self):
        p1 = self.characters[0]
        p2 = self.characters[1]
        if (not p1.is_moving) and (not p2.is_moving):
            if not self.life.is_alive():
                p1.die()
                p2.die() 
