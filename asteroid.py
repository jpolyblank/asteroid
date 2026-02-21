from circleshape import CircleShape
import pygame
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED


class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)

    def draw(self, surface, LINE_WIDTH):
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)

    def uodate(self, dt):
        self.position += self.velocity * dt
    
    
