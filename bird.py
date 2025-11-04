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
        if(self.dir == 1):
            self.image.clip_composite_draw(int(self.frameX) * int(100), self.frameY * int(100), int(100), int(100), 0, '', self.x, self.y, 50, 50)
        elif(self.dir == -1):
            self.image.clip_composite_draw(int(self.frameX) * int(100), self.frameY * int(100), int(100), int(100), 0, 'h', self.x, self.y, 50, 50)
    def update(self):