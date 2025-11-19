import pygame
from circleshape import CircleShape
import constants
from shot import Shot
class Player(CircleShape):

    def __init__(self, x, y, radius=constants.PLAYER_RADIUS):
        super().__init__(x, y, radius)
        self.rotation = 0
        self.cooldown_timer = 0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]


    def draw(self, screen):
        pygame.draw.polygon(
            screen,
            "white",
            self.triangle(),
            constants.LINE_WIDTH,
        )
    
    def rotate(self, dt):
        self.rotation += constants.PLAYER_TURN_SPEED * dt

    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.cooldown_timer -= dt

        if keys[pygame.K_LEFT]:
            self.rotate(-dt)
        if keys[pygame.K_RIGHT]:
            self.rotate(dt)
        if keys[pygame.K_UP]:
            self.move(dt)
        if keys[pygame.K_DOWN]:
            self.move(-dt)  # Could implement reverse movement here
        
        if keys[pygame.K_SPACE]:
            if self.cooldown_timer <= 0:
                self.shoot()
                self.cooldown_timer = constants.PLAYER_SHOOT_COOLDOWN_SECONDS
        
    def move(self, dt):
        forward = pygame.Vector2(0,1).rotate(self.rotation)
        self.position += forward * constants.PLAYER_SPEED * dt

    def shoot(self):
        shot = Shot(self.position.x, self.position.y, constants.SHOT_RADIUS, pygame.Vector2(0, 1).rotate(self.rotation) * constants.PLAYER_SHOOT_SPEED)
        # Assuming the first container is the shots group
        