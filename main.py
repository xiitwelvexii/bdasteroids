import pygame, constants
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state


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

    while True:
        #print("what is happenng?")
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        pygame.Surface.fill(screen, (0,0,0))
        screen.blit(text_surface, (250, 250))
        pygame.display.flip()
        dt = aclock.tick(60) / 1000
        print(f"{dt}")

    



if __name__ == "__main__":
    main()
