#shot file

import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, SHOT_RADIUS, PLAYER_SHOOT_SPEED


class Shot(CircleShape):
    def __init__(self, x: float, y: float, radius, velocity) -> None:
        super().__init__(x, y, radius)
        self.width = LINE_WIDTH
        self.radius = SHOT_RADIUS
        self.velocity = velocity
                

    #def __init__(self, position, rotation) -> None:
    #    super().__init__(x, y, radius)
    #    self.radius = SHOT_RADIUS
    #    self.rotation = rotation
    #    self.velocity = pygame.Vector2(0, 1) + self.rotation
    #    self.width = LINE_WIDTH


    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, (255,255,255), self.position, self.radius, self.width)
    
    def update(self, dt):
        self.position += self.velocity * dt


