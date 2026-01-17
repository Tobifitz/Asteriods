import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import *
from AsteroidField import *
from Asteroid import *
from shot import *

def main():
    pygame.init()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    AsteroidField.containers = (updatable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    shot.containers = (shots, updatable, drawable)
    Player1 = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT /2)
    AsteroidField1 = AsteroidField()
    while(True):
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.quit:
                return
        screen.fill("black")
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(Player1):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for thing in drawable:
            thing.draw(screen)
        for asteroid in asteroids:
            for shoting in shots:
                if asteroid.collides_with(shoting):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shoting.kill()
        pygame.display.flip()
        dt = clock.tick(60) / 1000



if __name__ == "__main__":
    main()
