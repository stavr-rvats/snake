
import pygame
import random

pygame.init()
pygame.font.init()
game_font = pygame.font.Font("font.ttf", 72)
title = pygame.font.Font("font.ttf", 36)
subtitle = pygame.font.Font("font.ttf", 16)

#useful function for displaying text
def text_display(text_render, x=0, y=0):
    text_rect = text_render.get_rect()
    text_rect.center = (x,y)
    screen.blit(text_render,text_rect)


x_val = 1280
y_val = 720
half_x = x_val // 2
half_y = y_val // 2
CEL_SIZE = 40
GRID_WIDTH = x_val // CEL_SIZE
GRID_HEIGHT = y_val // CEL_SIZE

#color values, pretty self-explanatory.

#background[0] - snake color 1[1] - snake color 2[2] - apple color[3] - grid color[4]

colors = {1: [(18, 18, 28),(50, 220, 100),(28, 145, 62),(255, 70, 70),(45, 45, 55)], #default
          2: [(12, 12, 12),(180, 180, 180),(90, 90, 90),(230, 230, 230),(45, 45, 55)], #black
          3: [(12, 20, 40), (80, 170, 255), (35, 100, 190), (255, 190, 70), (35, 55, 85)], #blue
          4: [(35, 12, 15), (255, 100, 100), (180, 45, 55), (255, 210, 90), (75, 35, 40)], #red
          5: [(35, 30, 12), (255, 220, 80), (200, 155, 35), (255, 100, 80), (75, 65, 35)], #yellow
          }

current_palette = 1

def color_change():
    global current_palette; current_palette += 1
    if current_palette > len(colors): current_palette = 1
    return current_palette

def button(text, txtx,txty, r,g,b):
    color_text = subtitle.render(text, True, (255,255,255))
    color_text_rect = color_text.get_rect()
    color_text_rect.center = (txtx, txty)
    color_rect = pygame.Rect(0,0, 120,40); color_rect.center = (color_text_rect.centerx, color_text_rect.centery)
    pygame.draw.rect(screen, (r,g,b), color_rect)
    screen.blit(color_text, color_text_rect)
    return color_rect


screen = pygame.display.set_mode((x_val, y_val))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()

running = True

#create the head
snake = [
    [GRID_WIDTH // 2 * CEL_SIZE, GRID_HEIGHT // 2 * CEL_SIZE]
]

direction = ""
next_direction = ""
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

#resets the game whenever called
def reset_game():
    global apples; global snake
    global apple_eaten; global grow
    global direction; global next_direction
    snake = [[GRID_WIDTH // 2 * CEL_SIZE, GRID_HEIGHT // 2 * CEL_SIZE]]
    apples = [spawn_apple()]; apple_eaten = 0
    direction = ""
    next_direction = ""
    grow = False

#starting on the main menu
game_event = "m"

while running:

    #main menu
    if game_event == "m":

        screen.fill(colors[current_palette][0])

        settingrect = pygame.Rect((half_x), (half_y), 150, 40)
        settingrect.center = (half_x,half_y + 100)
        pygame.draw.rect(screen, "gray", settingrect)


        settingstext = subtitle.render("Settings", True, (74, 74, 74))
        text_display(settingstext, half_x, half_y + 100)

        title_text = title.render("Snake", True, (255, 255, 255))
        text_display(title_text, half_x, half_y)

        sub_text = subtitle.render("Press enter to start", True, (255,255,255))
        text_display(sub_text, half_x, half_y + 50)

        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN: game_event = "g"
            if event.type == pygame.MOUSEBUTTONDOWN:
                if settingrect.collidepoint(event.pos): game_event = "s"

        pygame.display.flip()
    
    if game_event == "s":
        num = 0
        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE: game_event = "m"
            if event.type == pygame.MOUSEBUTTONDOWN:
                if color_rect.collidepoint(event.pos): color_change()
                if default.collidepoint(event.pos): current_palette = 1
                if black.collidepoint(event.pos): current_palette = 2
                if blue.collidepoint(event.pos): current_palette = 3
                if red.collidepoint(event.pos): current_palette = 4
                if yellow.collidepoint(event.pos): current_palette = 5

        screen.fill(colors[current_palette][0])

        title_text = title.render("Settings", True, (255, 255, 255))
        text_display(title_text, 200, 60)

        sub_text = subtitle.render("Press esc to go back", True, (255,255,255))
        text_display(sub_text, 200, 100)

        color_text = subtitle.render("Colors", True, (0,0,0))
        color_text_rect = color_text.get_rect()
        color_text_rect.center = (200, 200)
        color_rect = pygame.Rect(0,0, 120,40); color_rect.center = (color_text_rect.centerx, color_text_rect.centery)
        pygame.draw.rect(screen, "gray", color_rect)
        screen.blit(color_text, color_text_rect)

        default = button("default", 350,200, 74,74,74)
        black = button("black", 500,200, 0,0,0)
        blue = button("blue", 650,200, 35,55,85)
        red = button("red", 800,200, 75,35,40)
        yellow = button("yellow", 950,200, 75,65,35)

        pygame.display.flip()

    #game
    elif game_event == "g":
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False
                
            #checks for key press and modifies direction for later use
            if event.type == pygame.KEYDOWN:
                if (event.key == pygame.K_w or event.key == pygame.K_UP) and direction != "down":
                    next_direction = "up"
                if (event.key == pygame.K_s or event.key == pygame.K_DOWN) and direction != "up":
                    next_direction = "down"
                if (event.key == pygame.K_a or event.key == pygame.K_LEFT) and direction != "right":
                    next_direction = "left"
                if (event.key == pygame.K_d or event.key == pygame.K_RIGHT) and direction != "left":
                    next_direction = "right"

            if event.type == MOVE:
                direction = next_direction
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
                        game_event = "o"

                    #self collision
                    if new_head in snake[1:]:
                        game_event = "o"

        screen.fill(colors[current_palette][0])

        #for each segment of the snake, draw it
        for number,segment in enumerate(snake):
            rect = pygame.Rect(
                segment[0], segment[1],
                CEL_SIZE, CEL_SIZE
            )
            #switches between two colors
            if number % 2 == 0: pygame.draw.rect(screen, colors[current_palette][2], rect)
            else: pygame.draw.rect(screen, colors[current_palette][1], rect)

        #same thing but with apple
        for apple in apples:
            rect = pygame.Rect(
                apple[0], apple[1],
                CEL_SIZE, CEL_SIZE
            )
            pygame.draw.rect(screen, colors[current_palette][3], rect)

        #grid lines
        for x in range(0, x_val, CEL_SIZE):
            pygame.draw.line(
                screen, colors[current_palette][4],
                (x, 0), (x, y_val)
            )

        #grid lines continued...
        for y in range(0, y_val, CEL_SIZE):
            pygame.draw.line(
                screen, colors[current_palette][4],
                (0, y), (x_val, y)
            )

        #text render
        score_text = game_font.render(f"{apple_eaten}", True, (255, 255, 255))
        score_text.set_alpha(128); text_rect = score_text.get_rect()
        text_rect.center = (half_x, half_y)
        screen.blit(score_text, text_rect)

        pygame.display.flip()
        clock.tick(60)
    
    #game over screen
    elif game_event == "o":
        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN: game_event = "g"; reset_game()
                if event.key == pygame.K_ESCAPE: running = False
                if event.key == pygame.K_m: game_event = "m"; reset_game()
        screen.fill(colors[current_palette][0])

        title_text = title.render("GAME OVER", True, (255, 255, 255))
        text_display(title_text, half_x, half_y)

        res_text = subtitle.render("Enter: restart", True, (255,255,255))
        text_display(res_text, half_x, half_y + 50)

        m_text = subtitle.render("M: main menu", True, (255,255,255))
        text_display(m_text, half_x, half_y + 70)

        esc_text = subtitle.render("esc: exit", True, (255,255,255))
        text_display(esc_text, half_x, half_y + 90)

        pygame.display.flip()

pygame.quit()