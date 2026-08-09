import pygame
import random

# Initialize Pygame
pygame.init()

# Screen settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
CELL_SIZE = 20
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLUE = (0, 0, 200)

# Game clock
CLOCK = pygame.time.Clock()
FPS = 10

# Fonts
FONT = pygame.font.SysFont("arial", 30)
SMALL_FONT = pygame.font.SysFont("arial", 24)


def draw_text(text, color, x, y, font):
    rendered = font.render(text, True, color)
    SCREEN.blit(rendered, (x, y))


def draw_snake(snake_body):
    for segment in snake_body:
        pygame.draw.rect(SCREEN, GREEN, (segment[0], segment[1], CELL_SIZE, CELL_SIZE))
        pygame.draw.rect(SCREEN, BLACK, (segment[0], segment[1], CELL_SIZE, CELL_SIZE), 1)


def get_random_food_position():
    x = random.randrange(0, SCREEN_WIDTH // CELL_SIZE) * CELL_SIZE
    y = random.randrange(0, SCREEN_HEIGHT // CELL_SIZE) * CELL_SIZE
    return x, y


def game_loop():
    snake_body = [[SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2]]
    snake_length = 1
    direction_x = CELL_SIZE
    direction_y = 0

    food_position = get_random_food_position()
    score = 0

    game_over = False
    paused = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    return
                if event.key == pygame.K_SPACE:
                    paused = not paused
                if not paused and not game_over:
                    if event.key == pygame.K_LEFT and direction_x == 0:
                        direction_x = -CELL_SIZE
                        direction_y = 0
                    elif event.key == pygame.K_RIGHT and direction_x == 0:
                        direction_x = CELL_SIZE
                        direction_y = 0
                    elif event.key == pygame.K_UP and direction_y == 0:
                        direction_x = 0
                        direction_y = -CELL_SIZE
                    elif event.key == pygame.K_DOWN and direction_y == 0:
                        direction_x = 0
                        direction_y = CELL_SIZE
                if game_over and event.key == pygame.K_RETURN:
                    return game_loop()

        if not paused and not game_over:
            new_head = [snake_body[0][0] + direction_x, snake_body[0][1] + direction_y]
            snake_body.insert(0, new_head)

            if new_head[0] == food_position[0] and new_head[1] == food_position[1]:
                score += 1
                snake_length += 1
                food_position = get_random_food_position()
                while food_position in snake_body:
                    food_position = get_random_food_position()
            else:
                snake_body = snake_body[:snake_length]

            if (
                new_head[0] < 0
                or new_head[0] >= SCREEN_WIDTH
                or new_head[1] < 0
                or new_head[1] >= SCREEN_HEIGHT
            ):
                game_over = True

            if new_head in snake_body[1:]:
                game_over = True

        SCREEN.fill(BLACK)
        draw_snake(snake_body)
        pygame.draw.rect(SCREEN, RED, (food_position[0], food_position[1], CELL_SIZE, CELL_SIZE))
        draw_text(f"Score: {score}", WHITE, 10, 10, FONT)

        if paused and not game_over:
            draw_text("Paused - press SPACE to resume", BLUE, SCREEN_WIDTH // 8, SCREEN_HEIGHT // 2, SMALL_FONT)

        if game_over:
            draw_text("Game Over", RED, SCREEN_WIDTH // 3, SCREEN_HEIGHT // 3, FONT)
            draw_text("Press ENTER to play again or ESC to quit", WHITE, SCREEN_WIDTH // 6, SCREEN_HEIGHT // 2, SMALL_FONT)

        pygame.display.flip()
        CLOCK.tick(FPS)


if __name__ == "__main__":
    game_loop()
