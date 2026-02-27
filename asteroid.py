import random

import pygame

from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):
    """Base class for all asteroid types in the game."""

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen,
                           "white",
                           (self.position.x, self.position.y),
                           self.radius,
                           LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        ang = random.uniform(20,50)
        asteroid1_velocity = pygame.Vector2(self.velocity).rotate(ang)
        asteroid2_velocity = pygame.Vector2(self.velocity).rotate(-ang)
        asteroid1_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, asteroid1_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, asteroid1_radius)
        asteroid1.velocity = asteroid1_velocity
        asteroid2.velocity = asteroid2_velocity
