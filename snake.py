
import pygame
import random

pygame.init()
pygame.font.init()
font = pygame.font.Font("PressStart2P-Regular.ttf", 18)

x_val = 1280
y_val = 720

CEL_SIZE = 40
GRID_WIDTH = x_val // CEL_SIZE
GRID_HEIGHT = y_val // CEL_SIZE

BACKGROUND = (18, 18, 28)
SNAKE_COLOR = (50, 220, 100)
APPLE_COLOR = (255, 70, 70)
GRID_COLOR = (45, 45, 55)

screen = pygame.display.set_mode((x_val, y_val))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()

running = True

# The snake is now a list of positions.
# The first element is always the head.
snake = [
    [GRID_WIDTH // 2 * CEL_SIZE, GRID_HEIGHT // 2 * CEL_SIZE]
]

direction = ""
grow = False

MOVE = pygame.event.custom_type()
pygame.time.set_timer(MOVE, 100)

# Spawn the first apple
apples = []

def spawn_apple():
    while True:
        x = random.randint(0, GRID_WIDTH - 1) * CEL_SIZE
        y = random.randint(0, GRID_HEIGHT - 1) * CEL_SIZE

        if [x, y] not in snake:
            return [x, y]

apples.append(spawn_apple())

apple_eaten = 0

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w and direction != "down":
                direction = "up"
            if event.key == pygame.K_s and direction != "up":
                direction = "down"
            if event.key == pygame.K_a and direction != "right":
                direction = "left"
            if event.key == pygame.K_d and direction != "left":
                direction = "right"

        if event.type == MOVE:

            if direction:
                head_x, head_y = snake[0]

                if direction == "up":
                    head_y -= CEL_SIZE
                elif direction == "down":
                    head_y += CEL_SIZE
                elif direction == "left":
                    head_x -= CEL_SIZE
                elif direction == "right":
                    head_x += CEL_SIZE

                new_head = [head_x, head_y]

                snake.insert(0, new_head)

                # Check whether an apple was eaten
                if new_head in apples:
                    apples.remove(new_head)
                    apple_eaten += 1
                    grow = True

                # Only remove the last segment if we aren't growing
                if grow:
                    grow = False
                    apples.append(spawn_apple())
                else:
                    snake.pop()

                # Wall collision
                if (head_x < 0 or head_x >= x_val or
                    head_y < 0 or head_y >= y_val):
                    running = False

                # Self collision
                if new_head in snake[1:]:
                    running = False

    screen.fill(BACKGROUND)

    # Draw snake
    for segment in snake:
        rect = pygame.Rect(
            segment[0], segment[1],
            CEL_SIZE, CEL_SIZE
        )
        pygame.draw.rect(screen, SNAKE_COLOR, rect)

    # Draw apples
    for apple in apples:
        rect = pygame.Rect(
            apple[0], apple[1],
            CEL_SIZE, CEL_SIZE
        )
        pygame.draw.rect(screen, APPLE_COLOR, rect)

    # Draw grid
    for x in range(0, x_val, CEL_SIZE):
        pygame.draw.line(
            screen, GRID_COLOR,
            (x, 0), (x, y_val)
        )

    for y in range(0, y_val, CEL_SIZE):
        pygame.draw.line(
            screen, GRID_COLOR,
            (0, y), (x_val, y)
        )

    score_text = font.render(f"Score: {apple_eaten}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
