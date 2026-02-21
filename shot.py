from circleshape import CircleShape
import pygame
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, SHOT_RADIUS

class Shot(CircleShape):
    def __init__(self,x,y):
        super().__init__(x,y,SHOT_RADIUS)

    def draw(self,surface):
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)


    def update(self,dt):
        self.position += self.velocity * dt
