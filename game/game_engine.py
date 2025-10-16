import pygame
from .paddle import Paddle
from .ball import Ball

WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)
        self.game_over = False
        self.winner_text = ""
        self.WIN_SCORE = 5

        # Load sounds
        try:
            self.sound_paddle = pygame.mixer.Sound("sounds/paddle_hit.wav")
            self.sound_wall = pygame.mixer.Sound("sounds/wall_bounce.wav")
            self.sound_score = pygame.mixer.Sound("sounds/score.wav")
        except pygame.error as e:
            print("Error loading sound:", e)
            self.sound_paddle = None
            self.sound_wall = None
            self.sound_score = None

    # --- Input ---
    def handle_input(self):
        if not self.game_over:
            keys = pygame.key.get_pressed()
            if keys[pygame.K_w]:
                self.player.move(-10, self.height)
            if keys[pygame.K_s]:
                self.player.move(10, self.height)

    # --- Update ---
    def update(self):
        if self.game_over:
            return

        self.ball.move(self.player, self.ai, engine=self)

        # Score update
        if self.ball.x <= 0:
            self.ai_score += 1
            self.ball.reset()
            if self.sound_score:
                self.sound_score.play()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.ball.reset()
            if self.sound_score:
                self.sound_score.play()

        # AI movement
        self.ai.auto_track(self.ball, self.height)

        # Check game over
        self.check_game_over()

    # --- Render ---
    def render(self, screen):
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width // 2, 0), (self.width // 2, self.height))

        # Draw score
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width // 4, 20))
        screen.blit(ai_text, (self.width * 3 // 4, 20))

        # Game over
        if self.game_over:
            winner_surface = self.font.render(self.winner_text, True, WHITE)
            text_rect = winner_surface.get_rect(center=(self.width // 2, self.height // 2))
            screen.blit(winner_surface, text_rect)

    # --- Game logic ---
    def check_game_over(self):
        if self.player_score >= self.WIN_SCORE:
            self.game_over = True
            self.winner_text = "Player Wins!"
        elif self.ai_score >= self.WIN_SCORE:
            self.game_over = True
            self.winner_text = "AI Wins!"

    def reset_game(self, win_score):
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
        self.game_over = False
        self.winner_text = ""
        self.WIN_SCORE = win_score

    # --- Replay menu ---
    def show_replay_menu(self, screen):
        menu_font = pygame.font.SysFont("Arial", 28)
        options = [
            "Press 3 for Best of 3",
            "Press 5 for Best of 5",
            "Press 7 for Best of 7",
            "Press ESC to Exit"
        ]
        screen.fill((0, 0, 0))
        for i, text in enumerate(options):
            surf = menu_font.render(text, True, WHITE)
            rect = surf.get_rect(center=(self.width // 2, self.height // 2 - 60 + i*40))
            screen.blit(surf, rect)
        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_3:
                        self.reset_game(3)
                        waiting = False
                    elif event.key == pygame.K_5:
                        self.reset_game(5)
                        waiting = False
                    elif event.key == pygame.K_7:
                        self.reset_game(7)
                        waiting = False
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        exit()
