import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += (self.velocity * dt)

    def split(self):
        '''Splits the Asteroid into 2 smaller, faster Asteroids, unless it is Small'''
        # Kills itself; checks if Asteroid is Small, if so, stops.
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        # Set up variables for 2 new asteroids at the edge of the old asteroid, with angles diverging from the old one.
        new_rotation_angle = random.uniform(20, 50)
        asteroid1_angle = self.velocity.rotate(new_rotation_angle)
        asteroid2_angle = self.velocity.rotate(new_rotation_angle * -1)
        new_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS

        # Offset the new asteroids' center from the old center
        offset_1 = asteroid1_angle.normalize() * new_asteroid_radius * 1.2
        offset_2 = asteroid2_angle.normalize() * new_asteroid_radius * 1.2

        # Create 2 new, faster Asteroid objects
        asteroid1 = Asteroid(self.position.x + offset_1.x, self.position.y + offset_1.y, new_asteroid_radius)
        asteroid2 = Asteroid(self.position.x + offset_2.x, self.position.y + offset_2.y, new_asteroid_radius)
        asteroid1.velocity = asteroid1_angle * 1.2
        asteroid2.velocity = asteroid2_angle * 1.2
