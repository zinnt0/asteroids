
import pygame
import random
from circleshape import CircleShape
import constants
from constants import LINE_WIDTH, SCREEN_WIDTH, SCREEN_HEIGHT


class Asteroids(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        # Additional initialization for Asteroids can go here

    def draw(self, screen):

        pygame.draw.circle(
            screen,
            "white",
            (int(self.position.x), int(self.position.y)),
            self.radius,
            LINE_WIDTH,
        )
    
    def update(self, dt):

        self.position += self.velocity * dt
        # Wrap around screen edges
        if self.position.x < 0:
            self.position.x = SCREEN_WIDTH
        elif self.position.x > SCREEN_WIDTH:
            self.position.x = 0
        if self.position.y < 0:
            self.position.y = SCREEN_HEIGHT
        elif self.position.y > SCREEN_HEIGHT:
            self.position.y = 0
        
    def split(self):
        # Logic to split the asteroid into smaller ones
        self.kill()
        if self.radius < constants.ASTEROID_MIN_RADIUS:
            return  # Too small to split further
        dir = -1
        for _ in range(2):  # Create two smaller asteroids
            random_angle = random.uniform(20, 50)
            new_radius = self.radius - constants.ASTEROID_MIN_RADIUS
            new_asteroid = Asteroids(self.position.x, self.position.y, new_radius)
            new_velocity = self.velocity.rotate(dir * random_angle) * 1.2
            new_asteroid.velocity = new_velocity
            dir *= -1