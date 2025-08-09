# this allows us to use code from
# the open-source pygame library
# throughout this file
import pygame
from constants import *
from player import *
from asteroidfield import *
from asteroid import *
import sys

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    time_obj = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable  = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroidfield = AsteroidField()

    while True:
        for event in pygame.event.get():
            # print(event)
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)
        pygame.Surface.fill(screen, "black")
        for item in drawable:
            item.draw(screen)
        
        for obj in asteroids:
            if obj.collision(player):
                print("Game Over!")
                sys.exit()

            for shot in shots:
                if obj.collision(shot):
                    obj.split()
                    shot.kill()

        pygame.display.flip()
        dt = time_obj.tick(60) / 1000
        # print(dt)
if __name__ == "__main__":
    main()
