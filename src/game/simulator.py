from game.globals import TILE_SIZE
from objects.wall import Wall
from objects.door import Door
from objects.life import Life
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

    def play_character(self, character, direction):
        colliders_dict = self.anticipate_colliders(character, direction)

        if self.is_move_legal(colliders_dict):
            character.move(direction)
            self.life.descrease_moves()
            if not self.life.is_alive():
                character.die()

    def is_move_legal(self, colliders_dict):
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