
import pygame
import random

pygame.init()
pygame.font.init()
font = pygame.font.Font("snake/font.ttf", 18)

x_val = 1280
y_val = 720

CEL_SIZE = 40
GRID_WIDTH = x_val // CEL_SIZE
GRID_HEIGHT = y_val // CEL_SIZE

#color values, pretty self-explanatory.
BACKGROUND = (18, 18, 28)
SNAKE_COLOR = (50, 220, 100)
SNAKE_COLOR_2 = (28, 145, 62)
APPLE_COLOR = (255, 70, 70)
GRID_COLOR = (45, 45, 55)

screen = pygame.display.set_mode((x_val, y_val))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()

running = True

#create the head
snake = [
    [GRID_WIDTH // 2 * CEL_SIZE, GRID_HEIGHT // 2 * CEL_SIZE]
]

direction = ""
grow = False

#sets a timer for movement
MOVE = pygame.event.custom_type()
pygame.time.set_timer(MOVE, 100)

apples = []

#cute little spawner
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
            
        #checks for key press and modifies direction for later use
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

            #if a direction exists, then
            if direction:
                #store head positions for change
                head_x, head_y = snake[0]

                #this block moves initial head by cell size
                if direction == "up":
                    head_y -= CEL_SIZE
                elif direction == "down":
                    head_y += CEL_SIZE
                elif direction == "left":
                    head_x -= CEL_SIZE
                elif direction == "right":
                    head_x += CEL_SIZE

                new_head = [head_x, head_y]

                #new head position
                snake.insert(0, new_head)

                #checking for collision
                if new_head in apples:
                    apples.remove(new_head)
                    apple_eaten += 1
                    grow = True

                #if grow is true, then .pop() doesn't activate
                #which saves the old head creating a new segment
                if grow:
                    grow = False
                    apples.append(spawn_apple())
                else:
                    #necessary for popping the old head
                    #if no apples are eaten in the given frame, of course
                    snake.pop()

                #border collision
                if (head_x < 0 or head_x >= x_val or
                    head_y < 0 or head_y >= y_val):
                    running = False

                #self collision
                if new_head in snake[1:]:
                    running = False

    screen.fill(BACKGROUND)

    #for each segment of the snake, draw it
    for number,segment in enumerate(snake):
        rect = pygame.Rect(
            segment[0], segment[1],
            CEL_SIZE, CEL_SIZE
        )
        #switches between two colors
        if number % 2 == 0: pygame.draw.rect(screen, SNAKE_COLOR_2, rect)
        else: pygame.draw.rect(screen, SNAKE_COLOR, rect)

    #same thing but with apple
    for apple in apples:
        rect = pygame.Rect(
            apple[0], apple[1],
            CEL_SIZE, CEL_SIZE
        )
        pygame.draw.rect(screen, APPLE_COLOR, rect)

    #grid lines
    for x in range(0, x_val, CEL_SIZE):
        pygame.draw.line(
            screen, GRID_COLOR,
            (x, 0), (x, y_val)
        )

    #grid lines continued...
    for y in range(0, y_val, CEL_SIZE):
        pygame.draw.line(
            screen, GRID_COLOR,
            (0, y), (x_val, y)
        )

    #text render
    score_text = font.render(f"Score: {apple_eaten}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()