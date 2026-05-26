import pygame
import random


pygame.init()

# === Constants ===
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400
CELL_SIZE = 20
FPS = 10

BG_COLOR = (30,30,30)
SNAKE_COLOR = (138, 43, 226)
FOOD_COLOR = (127,255,212)

COLS = SCREEN_WIDTH // CELL_SIZE
ROWS = SCREEN_HEIGHT // CELL_SIZE

KEY_TO_DIR = {
    pygame.K_UP: (0, -1),
    pygame.K_DOWN: (0, 1),
    pygame.K_LEFT: (-1, 0),
    pygame.K_RIGHT: (1, 0)
}

# === SETUP ===
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Zmeika")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# === Helper Function ===
def spawn_food():
    while True:
        candidate = (random.randint(0, COLS - 1), random.randint(0, ROWS - 1))
        if candidate not in snake:
            return candidate


# === Game State ===
snake = [(10, 10)]
direction = (1, 0)
food = spawn_food()
game_over = False
score = 0
last_direction = (1,0)
top_score = 0

# === Game Loop ===
# 1. process events
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if not game_over:
               if event.key in KEY_TO_DIR:
                   new_dir = KEY_TO_DIR[event.key]
                   if (last_direction[0] + new_dir[0], last_direction[1] + new_dir[1]) != (0,0):
                       direction = new_dir
            else:
                if event.key == pygame.K_r:
                    snake = [(10,10)]
                    direction = (1,0)
                    last_direction = (1,0)
                    food = spawn_food()
                    game_over = False
                    score = 0


    # 2. Update state
    if not game_over:
        head_col, head_row = snake[0]
        new_head = (head_col + direction[0], head_row + direction[1])
        last_direction = direction
    # Boundary Check
        new_col, new_row = new_head
        if new_col < 0 or new_col >= COLS or new_row < 0 or new_row >= ROWS:
            game_over = True
        else:
            if new_head in snake[1:]:
                game_over = True
            elif new_head == food:
                snake = [new_head] + snake
                food = spawn_food()
                score += 1
                if score > top_score:
                    top_score = score
            else:
                snake = [new_head] + snake[:-1]


    # 3. Render
    screen.fill(BG_COLOR)

    food_rect = pygame.Rect(
        food[0] * CELL_SIZE,
        food[1] * CELL_SIZE,
        CELL_SIZE,
        CELL_SIZE
    )
    pygame.draw.rect(screen, FOOD_COLOR, food_rect)

    for segment in snake:
        col, row = segment
        rect = pygame.Rect(
            col * CELL_SIZE,
            row * CELL_SIZE,
            CELL_SIZE,
            CELL_SIZE
        )
        pygame.draw.rect(screen, SNAKE_COLOR, rect)

    score_text = font.render(f"Score: {score}", True, (212,175,55))
    screen.blit(score_text, (10,10))
    top_score_text = font.render(f"Top Score: {top_score}", True, (212,175,55))
    screen.blit(top_score_text, (440, 10))

    if game_over:
        text_surface = font.render("Game Over", True, (120,14,0))
        text_rect = text_surface.get_rect(center =(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
        screen.blit(text_surface, text_rect)

        restart_text = font.render("Press R to restart", True, (120,14,0))
        restart_rect = text_surface.get_rect(center =(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30))
        screen.blit(restart_text, restart_rect)
    pygame.display.flip()



    # 4. Tick clock
    clock.tick(FPS)
pygame.quit()
