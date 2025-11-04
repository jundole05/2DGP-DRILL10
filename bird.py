from pico2d import *
import game_world
import game_framework

# 새들의 크기
PIXEL_PER_METER_X = (146.0 / 1.5)
PIXEL_PER_METER_Y = (118.0 / 1.5)


# 새의 속도
BIRD_RUN_SPEED_KMPH = 5.0
BIRD_RUN_SPEED_MPM = (BIRD_RUN_SPEED_KMPH * 1000.0 / 60.0)
BIRD_RUN_SPEED_MPS = (BIRD_RUN_SPEED_MPM / 60.0)
BIRD_RUN_SPEED_PPS_X = (BIRD_RUN_SPEED_MPS * PIXEL_PER_METER_X)

# 날개짓 속도
BIRD_TIME_PER_ACTION = 0.3
BIRD_ACTION_PER_TIME = 1.0 / BIRD_TIME_PER_ACTION
BIRD_FRAMES_PER_ACTION_0 = 5
BIRD_FRAMES_PER_ACTION_1 = 6

class Bird:
    image = None

    def __init__(self, x, y):
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
        self.x, self.y = x, y
        self.dir = 1
        self.frameX = 0
        self.frameY = 2

    def draw(self):
        if(self.dir == 1):
            self.image.clip_composite_draw(int(self.frameX) * int(183.6), self.frameY * int(168.6), int(183.6), int(168.6), 0, '', self.x, self.y, PIXEL_PER_METER_X, PIXEL_PER_METER_Y)
        elif(self.dir == -1):
            self.image.clip_composite_draw(int(self.frameX) * int(183.6), self.frameY * int(168.6), int(183.6), int(168.6), 0, 'h', self.x, self.y, PIXEL_PER_METER_X, PIXEL_PER_METER_Y)
    def update(self):
        self.x += BIRD_RUN_SPEED_PPS_X * game_framework.frame_time * self.dir
        if(self.frameY == 2):
            self.frameX = (self.frameX + BIRD_FRAMES_PER_ACTION_1 * BIRD_ACTION_PER_TIME * game_framework.frame_time) % 6
            if(self.frameX > 5):
                self.frameX = 0
                self.frameY -= 1
        elif(self.frameY == 1):
            self.frameX = (self.frameX + BIRD_FRAMES_PER_ACTION_1 * BIRD_ACTION_PER_TIME * game_framework.frame_time) % 6
            if(self.frameX > 4):
                self.frameX = 0
                self.frameY -= 1
        elif(self.frameY == 0):
            self.frameX = (self.frameX + BIRD_FRAMES_PER_ACTION_0 * BIRD_ACTION_PER_TIME * game_framework.frame_time) % 5
            if (self.frameX > 4):
                self.frameY = 2
                self.frameX = 0

        if(self.x >= 1600 - (PIXEL_PER_METER_X / 4)):
            self.dir = -1
        elif(self.x <= (PIXEL_PER_METER_X / 4)):
            self.dir = 1