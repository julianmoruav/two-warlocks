#!/usr/bin/env python
# -*- coding: utf-8 -*-
import pygame as pg

class Key(pg.sprite.Sprite):
    """Class for the Key that opens the locked Door."""

    def __init__(self, x, y):
        super().__init__()
        self.name = 'K'
        self.image = pg.image.load("../assets/items/key.bmp")
        self.rect = self.image.get_rect()
        self.rect.x = x+7
        self.rect.y = y+12

    def update(self):
        pass
