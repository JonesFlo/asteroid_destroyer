import pygame
from constants import *
from player import Player

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Asteroids Game")
    game_clock = pygame.time.Clock()
    dt = 0.0
    player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)  # Create player at center of screen 


    # Main game loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0, 0, 0))  # Clear the screen with black
        player.draw(screen)  # Draw the player
        player.update(dt)
        pygame.display.flip()  # Update the display
        dt = game_clock.tick(60)/1000  # Limit to 60 FPS
        
    
    
    
    
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
