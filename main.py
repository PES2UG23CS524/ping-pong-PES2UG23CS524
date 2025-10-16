import pygame
from game.game_engine import GameEngine

# Initialize pygame and mixer for sounds
pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

BLACK = (0, 0, 0)
FPS = 60
clock = pygame.time.Clock()

# Create game engine
engine = GameEngine(WIDTH, HEIGHT)

def main():
    running = True
    while running:
        SCREEN.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        engine.handle_input()
        engine.update()
        engine.render(SCREEN)

        pygame.display.flip()
        clock.tick(FPS)

        # Game over handling
        if engine.game_over:
            engine.show_replay_menu(SCREEN)

if __name__ == "__main__":
    main()
