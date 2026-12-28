import pygame
import sys
from constants import *
from logger import log_state
from player import *
from circleshape import *
from asteroid import *
from asteroidfield import AsteroidField
from logger import log_event
from shot import *

def main():
    pygame.init()
    pygame.time.Clock()
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    field = AsteroidField()
    p = Player(x, y)
    asteroids_shot = 0
    
    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for a in asteroids:
            for s in shots:
                if s.collides_with(a) == True:
                    log_event("asteroid_shot")
                    asteroids_shot += 1
                    s.kill()
                    a.split()
            if p.collides_with(a) == True:
                log_event("player_hit")
                print("Game over!")
                print(f"Asteroids shot: {asteroids_shot}")
                sys.exit()

        for d in drawable:
            d.draw(screen)
        dt = pygame.time.Clock().tick(60) / 1000
        pygame.display.flip()
    

if __name__ == "__main__":
    main()
