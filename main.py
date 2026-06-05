#bdasteroids main

import pygame, sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS, LINE_WIDTH
from logger import log_state, log_event
from player import *
from circleshape import CircleShape
from asteroidfield import AsteroidField
from asteroid import Asteroid


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: SCREEN_WIDTH")
    print(f"Screen height: SCREEN_HEIGHT")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    #initialize gameclock for fps
    aclock = pygame.time.Clock()
    #variable for tracking time
    dt = 0.0

    font = pygame.font.Font(None, 74)
    text_surface = font.render(f"{dt}", True, (255,255,255))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)

    
    af1 = AsteroidField()
    Player.containers = (updatable, drawable)
    p1 = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))

    #print(f"{p1}")

    while True:
        #print("what is happenng?")
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        pygame.Surface.fill(screen, (0,0,0))
        for p in updatable:
            p.update(dt)


            

        for o in drawable:
            o.draw(screen)

        for a in asteroids:
            if  a.collides_with(p1) == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        pygame.display.flip()
        dt = aclock.tick(60) / 1000

    



if __name__ == "__main__":
    main()
