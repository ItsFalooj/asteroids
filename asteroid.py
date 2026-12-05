import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position = self.position + (self.velocity * dt)

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        rand_deg = random.uniform(20, 50)
        new_rote1 = self.velocity.rotate(rand_deg)
        new_rote2 = self.velocity.rotate(-rand_deg)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        mini_aster1 = Asteroid(self.position.x, self.position.y, new_radius)
        mini_aster2 = Asteroid(self.position.x, self.position.y, new_radius)
        mini_aster1.velocity = new_rote1 * 1.2
        mini_aster2.velocity = new_rote2 * 1.2
