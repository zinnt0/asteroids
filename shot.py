import pygame
from circleshape import CircleShape
import constants
class Shot(CircleShape):
    def __init__(self, x, y, radius, velocity):
        super().__init__(x, y, radius)
        self.velocity = velocity

    def update(self, dt):
        self.position += self.velocity * dt
        # Add logic to remove the shot if it goes off-screen or hits something
        if self.position.x < 0 or self.position.x > constants.SCREEN_WIDTH or \
           self.position.y < 0 or self.position.y > constants.SCREEN_HEIGHT:
            self.kill()

    def draw(self, screen):
        pygame.draw.circle(screen,
                            (255, 0, 0),
                            (int(self.position.x),
                            int(self.position.y)),
                            self.radius)
        