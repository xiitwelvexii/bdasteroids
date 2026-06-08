#bdasteroids player

import pygame
from constants import PLAYER_RADIUS, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, SHOT_RADIUS
from circleshape import CircleShape
from shot import *


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0


# in the Player class
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]    

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.polygon(screen, (255,255,255), self.triangle())
        # must override

    def rotate(self, dt: float):
        return (PLAYER_TURN_SPEED * dt) + self.rotation
        
    def update(self, dt: float) -> None:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotation = self.rotate(dt)
        if keys[pygame.K_d]:
            self.rotation = self.rotate(-1 * dt)
            #print("turnleft")
        if keys[pygame.K_w]:
            self.position = self.move(dt)
        if keys[pygame.K_s]:
            self.position = self.move(-1 * dt)
        if keys[pygame.K_SPACE]:
            s1 = self.shoot()

    def move(self, dt: float) -> None:
        #print("youmoved")
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        return self.position + rotated_with_speed_vector

    def shoot(self):
        shotvel = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
        return Shot(self.position[0], self.position[1], SHOT_RADIUS, shotvel)

