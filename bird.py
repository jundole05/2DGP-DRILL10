from pico2d import *
import game_world
import game_framework

class Bird:
    image = None

    def __init__(self, x, y):
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
        self.x, self.y = x, y
        self.dir = 1
        self.frameX = 0
        self.frameY = 0

    def draw(self):

    def update(self):