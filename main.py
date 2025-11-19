import pygame
import sys
import constants
from logger import log_state, log_event
from player import Player
from asteroids import Asteroids
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(F"Screen width: {constants.SCREEN_WIDTH}")
    print(F"Screen height: {constants.SCREEN_HEIGHT}")

    #instantiate game objects here
    player = Player(constants.SCREEN_WIDTH // 2, constants.SCREEN_HEIGHT // 2)
    updatable = pygame.sprite.Group()
    updatable.add(player)
    drawable = pygame.sprite.Group()
    drawable.add(player)
    Player.containers = updatable, drawable

    asteroids = pygame.sprite.Group()
    Asteroids.containers = asteroids, drawable, updatable

    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()

    shots = pygame.sprite.Group()
    Shot.containers = shots, updatable, drawable


    running = True
    while running:

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        
        screen.fill("black")
        for entity in drawable:
            entity.draw(screen)
        for entity in updatable:
            entity.update(dt)
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_split")
                    asteroid.split()
                    shot.kill()
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
        log_state()
        pygame.display.flip()
        dt = clock.tick(60)/1000

    pygame.quit()

if __name__ == "__main__":
    main()
