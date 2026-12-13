import sys

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # Start the pygame app
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0.0

    # Groups different objects into different sprite.Group()s
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Add Objects containers to each group
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    # Instantiate Player and AsteroidField objects
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    AsteroidField()

    while True:
        # Logging
        log_state()

        # If the user closes the application window, quits
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Creates a black background
        screen.fill("black")

        # Updates the positions of all updatable objects
        updatable.update(dt)
        # Draws all drawable objects on-screen
        for sprite in drawable:
            sprite.draw(screen)

        # Loop over every asteroid on the field
        for asteroid in asteroids:
            # Loop over every shot visible
            for shot in shots:
                # Check if any bullet collides with current asteroid
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
                    break

            # Check if the player collides with current asteroid
            if asteroid.alive() and player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                # Quits
                sys.exit()

        pygame.display.flip()

        # Calculate Delta Time
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
