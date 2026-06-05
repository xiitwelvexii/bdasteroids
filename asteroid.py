#asteroids file

import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH



class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        self.width = LINE_WIDTH



    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, (255,255,255), self.position, self.radius, self.width)
    
    def update(self, dt):
        self.position += self.velocity * dt
