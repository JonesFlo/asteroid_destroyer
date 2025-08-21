import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids Game")
    game_clock = pygame.time.Clock()
    

    updatable = pygame.sprite.Group() 
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()  # Group for asteroids
    shots = pygame.sprite.Group()  # Group for shots


    # Create a group for asteroids
    
    Asteroid.containers = (asteroids, updatable, drawable)  # Set containers for asteroids
    AsteroidField.containers = updatable  # Set containers for the asteroid field (must be a tuple)
    asteroid_field = AsteroidField()  # Create an AsteroidField object

    Player.containers = (updatable, drawable)  # Set containers for the player
    player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)  # Create player at center of screen
    dt = 0.0

    Shot.containers = (shots, updatable, drawable)  # Set containers for shots


    # Main game loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        updatable.update(dt)


        for asteroid in asteroids:
            if asteroid.collide(player):
                print("Game Over!")
                sys.exit()
            for shot in shots:
                if asteroid.collide(shot):
                    shot.kill()
                    asteroid.split()
        

        screen.fill((0, 0, 0))  # Clear the screen with black

        for obj in drawable:
            obj.draw(screen)  # Draw all drawable objects


        pygame.display.flip()  # Update the display

        dt = game_clock.tick(60) / 1000  # Limit to 60 FPS


if __name__ == "__main__":
    main()
