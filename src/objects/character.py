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
        self.face_direction = 'down'
        self.current_sprite = 0
        self.image = ('down', 0)
        self.is_moving = False
        self.current_animation_step = 0
        self.max_animation_steps = 8
        self._rect = self.image.get_rect()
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

    @property
    def rect(self):
        return self._rect

    def step(self, direction, step_number):
        # change the active image sprite
        current_sprites = self.sprites[direction]
        num_sprites = len(current_sprites)
        next_step = (step_number + 1) % num_sprites
        self.image = (direction, next_step)

        # change the rect location
        if direction == "up":
            self._rect.y -= self.speed    
        elif direction == "down":
            self._rect.y += self.speed
        elif direction == "left":
            self._rect.x -= self.speed
        elif direction == "right":
            self._rect.x += self.speed    

    def move(self, direction: str):
        self.is_moving = True
        self.face_direction = direction
        self.current_animation_step = 0
        
    def update(self):
        if self.is_moving == True:
            if self.current_animation_step < self.max_animation_steps:
                self.current_animation_step += 1
                self.step(self.face_direction, self.current_animation_step)
            else:
                self.is_moving = False
                self.image = (self.face_direction, 0)

        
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