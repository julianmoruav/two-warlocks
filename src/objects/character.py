import pygame as pg

# Names of the files for each of the sprites:
sprites_files = {
    'up': [
        'up_still.png',
        'up_walk1.png',
        'up_still.png',
        'up_walk2.png'
    ],
    'down': [
        'down_still.png',
        'down_walk1.png',
        'down_still.png',
        'down_walk2.png'
    ],
    'left': [
        'left_still.png',
        'left_walk.png'
    ],
    'right': [
        'right_still.png',
        'right_walk.png'
    ],
    'dead': ['dead.png']
} 

class Character(pg.sprite.Sprite):
    ''' Class for a player '''

    def __init__(self, name, sprites_dir, pos):
        super().__init__()
        self.name = name
        self.sprites = sprites_dir
        self.image = ('down', 0)
        self.rect.x = pos[0]
        self.rect.y = pos[1]
        self.speed = 4
        
    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, n: str):
        self._name = n

    @property
    def sprites(self) -> dict:
        return self._sprites

    @sprites.setter
    def sprites(self, directory: str):
        self._sprites = dict()
        for direction in sprites_files:
            sprites = list()
            for sp in sprites_files[direction]:
                try:
                    sprites.append( pg.image.load(f'{directory}/{sp}') )
                except:
                    pass
            self._sprites[direction] = sprites

    @property
    def image(self):
        return self._image

    @image.setter
    def image(self, args):
        (direction, idx) = args
        self._image = self.sprites[direction][idx]
        self._rect = self.image.get_rect()

    @property
    def rect(self):
        return self._rect

    def move(self, direction: str):
        current_sprites = self.sprites[direction]
        num_sprites = len(current_sprites)
        idx = (current_sprites.index(self.image) + 1) % num_sprites
        self.image = (direction, idx)    

    def update(self, screen):
        screen.blit(self.image, self.rect)   
        
class Alice(Character):
    def __init__(self, x, y):
        super().__init__(
            name = 'M',
            # TODO: draw sprites for Alice
            sprites_dir = '../assets/bob',
            pos = (x, y)
        )

class Bob(Character):
    def __init__(self, x, y):
        super().__init__(
            name = 'L',
            sprites_dir = '../assets/bob',
            pos = (x, y)
        )

class Zombie(Character):
    def __init__(self, x, y):
        super().__init__(
            name = 'K',
            # TODO: draw sprites for Zombie
            sprites_dir = '../assets/bob',
            pos = (x, y)
        )