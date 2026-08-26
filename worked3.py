import pygame
import random
import sys

# --- Configuration ---
WINDOW_WIDTH = 600
WINDOW_HEIGHT = 400
CELL_SIZE = 20
FPS = 10

# Colors (R, G, B)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 155, 0)
RED = (220, 50, 50)
GRAY = (100, 100, 100)

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)


class SnakeGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.font_large = pygame.font.SysFont("Arial", 48, bold=True)
        self.font_medium = pygame.font.SysFont("Arial", 32)
        self.font_small = pygame.font.SysFont("Arial", 24)
        self.state = "MENU"  # MENU, PLAYING, GAME_OVER
        self.reset_game()

    def reset_game(self):
        """Reset game state for a new round."""
        center_x = WINDOW_WIDTH // CELL_SIZE // 2
        center_y = WINDOW_HEIGHT // CELL_SIZE // 2
        self.snake = [(center_x, center_y), (center_x - 1, center_y), (center_x - 2, center_y)]
        self.direction = RIGHT
        self.next_direction = RIGHT
        self.score = 0
        self.food = self._spawn_food()
        self.alive = True

    def _spawn_food(self):
        """Place food in a random position not occupied by the snake."""
        while True:
            x = random.randint(0, WINDOW_WIDTH // CELL_SIZE - 1)
            y = random.randint(0, WINDOW_HEIGHT // CELL_SIZE - 1)
            if (x, y) not in self.snake:
                return (x, y)

    def handle_input(self):
        """Process all events and input based on current state."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if self.state == "MENU":
                    if event.key == pygame.K_RETURN:
                        self.reset_game()
                        self.state = "PLAYING"
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

                elif self.state == "PLAYING":
                    # Prevent reversing direction directly
                    if event.key == pygame.K_UP and self.direction != DOWN:
                        self.next_direction = UP
                    elif event.key == pygame.K_DOWN and self.direction != UP:
                        self.next_direction = DOWN
                    elif event.key == pygame.K_LEFT and self.direction != RIGHT:
                        self.next_direction = LEFT
                    elif event.key == pygame.K_RIGHT and self.direction != LEFT:
                        self.next_direction = RIGHT
                    elif event.key == pygame.K_ESCAPE:
                        self.state = "MENU"

                elif self.state == "GAME_OVER":
                    if event.key == pygame.K_RETURN:
                        self.reset_game()
                        self.state = "PLAYING"
                    elif event.key == pygame.K_ESCAPE:
                        self.state = "MENU"

    def update(self):
        """Update game logic (only when playing)."""
        if self.state != "PLAYING":
            return

        self.direction = self.next_direction
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        # Check wall collision
        cols = WINDOW_WIDTH // CELL_SIZE
        rows = WINDOW_HEIGHT // CELL_SIZE
        nx, ny = new_head
        if nx < 0 or nx >= cols or ny < 0 or ny >= rows:
            self.alive = False
            self.state = "GAME_OVER"
            return

        # Check self-collision
        if new_head in self.snake:
            self.alive = False
            self.state = "GAME_OVER"
            return

        # Move snake
        self.snake.insert(0, new_head)

        # Check food consumption
        if new_head == self.food:
            self.score += 10
            self.food = self._spawn_food()
        else:
            self.snake.pop()

    def draw_text_centered(self, text, font, color, y_offset):
        """Helper to draw centered text."""
        surface = font.render(text, True, color)
        rect = surface.get_rect(center=(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2 + y_offset))
        self.screen.blit(surface, rect)

    def draw(self):
        """Render everything based on current state."""
        self.screen.fill(BLACK)

        if self.state == "MENU":
            self.draw_text_centered("SNAKE", self.font_large, GREEN, -60)
            self.draw_text_centered("Press ENTER to Start", self.font_medium, WHITE, 0)
            self.draw_text_centered("Press ESC to Quit", self.font_small, GRAY, 50)

        elif self.state == "PLAYING":
            # Draw food
            fx, fy = self.food
            pygame.draw.rect(self.screen, RED,
                             (fx * CELL_SIZE, fy * CELL_SIZE, CELL_SIZE, CELL_SIZE))

            # Draw snake
            for i, (sx, sy) in enumerate(self.snake):
                color = DARK_GREEN if i == 0 else GREEN
                pygame.draw.rect(self.screen, color,
                                 (sx * CELL_SIZE, sy * CELL_SIZE, CELL_SIZE, CELL_SIZE))
                # Grid border effect
                pygame.draw.rect(self.screen, BLACK,
                                 (sx * CELL_SIZE, sy * CELL_SIZE, CELL_SIZE, CELL_SIZE), 1)

            # Draw score
            score_surf = self.font_small.render(f"Score: {self.score}", True, WHITE)
            self.screen.blit(score_surf, (10, 10))

        elif self.state == "GAME_OVER":
            self.draw_text_centered("GAME OVER", self.font_large, RED, -60)
            self.draw_text_centered(f"Score: {self.score}", self.font_medium, WHITE, 0)
            self.draw_text_centered("ENTER to Retry | ESC for Menu", self.font_small, GRAY, 50)

        pygame.display.flip()

    def run(self):
        """Main game loop."""
        while True:
            self.handle_input()
            self.update()
            self.draw()
            self.clock.tick(FPS)


if __name__ == "__main__":
    game = SnakeGame()
    game.run()
