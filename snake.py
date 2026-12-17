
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

display_settings = {
    "resolution": (1280, 720),
    "cell_size": 40,
    "fullscreen": False,
    "fps": 60
}

#display settings

x_val,y_val = display_settings["resolution"]
half_x = x_val // 2
half_y = y_val // 2
CEL_SIZE = display_settings["cell_size"]
GRID_WIDTH = x_val // CEL_SIZE
GRID_HEIGHT = y_val // CEL_SIZE

def change_resolution(width, height):
    global screen, x_val, y_val
    global half_x, half_y
    global GRID_WIDTH, GRID_HEIGHT

    display_settings["resolution"] = (width, height)

    x_val, y_val = width, height
    half_x = x_val // 2
    half_y = y_val // 2

    GRID_WIDTH = x_val // CEL_SIZE
    GRID_HEIGHT = y_val // CEL_SIZE

    screen = pygame.display.set_mode((width, height))

    reset_game()

screen = pygame.display.set_mode((x_val, y_val))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()


#everything related to color

#background[0] - snake color 1[1] - snake color 2[2] - apple color[3] - grid color[4]
colors = {1: [(18, 18, 28),(50, 220, 100),(28, 145, 62),(255, 70, 70),(45, 45, 55)], #default
          2: [(12, 12, 12),(180, 180, 180),(90, 90, 90),(230, 230, 230),(45, 45, 55)], #black
          3: [(12, 20, 40), (80, 170, 255), (35, 100, 190), (255, 190, 70), (35, 55, 85)], #blue
          4: [(35, 12, 15), (255, 100, 100), (180, 45, 55), (255, 210, 90), (75, 35, 40)], #red
          5: [(35, 30, 12), (255, 220, 80), (200, 155, 35), (255, 100, 80), (75, 65, 35)], #yellow
          6: [(25, 15, 40),(190, 120, 255),(110, 65, 180),(255, 120, 210),(65, 40, 85)], #purple
          7: [(8, 35, 45),(70, 220, 210),(25, 140, 155),(255, 170, 80),(25, 75, 85)], #ocean
          8: [(45, 20, 35),(255, 150, 190),(190, 75, 125),(255, 220, 230),(90, 45, 70)], #sakura
          9: [(15, 25, 15),(170, 255, 50),(85, 160, 25),(255, 80, 40),(45, 75, 35)], #toxic
         10: [(45, 20, 30),(255, 145, 80),(200, 75, 55),(255, 220, 120),(95, 45, 45)], #sunset
         11: [(15, 30, 50),(170, 225, 255),(75, 145, 200),(255, 255, 255),(40, 70, 100)], #arctic
         12: [(15, 40, 35),(130, 255, 190),(55, 165, 115),(255, 210, 100),(40, 85, 70)], #mint
         13: [(15, 10, 30),(255, 50, 220),(120, 40, 200),(50, 255, 240),(55, 35, 85)], #neon
         14: [(235, 235, 235),(255, 255, 255),(180, 180, 180),(100, 100, 100),(205, 205, 205)], #white
          }

current_palette = 1
color = (255,255,255)
num = 1

# CVAR - color variation
CVAR = pygame.event.custom_type()
pygame.time.set_timer(CVAR, 200)

def color_change():
    global current_palette; current_palette += 1
    if current_palette > len(colors): current_palette = 1
    return current_palette

def button(text, txtx,txty, r,g,b, font_size=16, width=120,height=40):
    font = pygame.font.Font("font.ttf", font_size)
    color_text = font.render(text, True, (255,255,255))
    color_text_rect = color_text.get_rect()
    color_text_rect.center = (txtx, txty)
    color_rect = pygame.Rect(0,0, width,height); color_rect.center = (color_text_rect.centerx, color_text_rect.centery)
    pygame.draw.rect(screen, (r,g,b), color_rect)
    screen.blit(color_text, color_text_rect)
    return color_rect

def draw_game():
    screen.fill(colors[current_palette][0])
    #draw snake
    for number, segment in enumerate(snake):
        rect = pygame.Rect(segment[0],segment[1], CEL_SIZE,CEL_SIZE)
        if number % 2 == 0: pygame.draw.rect(screen, colors[current_palette][2], rect)
        else: pygame.draw.rect(screen, colors[current_palette][1], rect)

    #draw apples
    for apple in apples:
        rect = pygame.Rect(apple[0],apple[1], CEL_SIZE,CEL_SIZE)
        pygame.draw.rect(screen, colors[current_palette][3], rect)

    #draw grid
    for x in range(0, x_val, CEL_SIZE):
        pygame.draw.line(screen, colors[current_palette][4], (x, 0),(x, y_val))

    for y in range(0, y_val, CEL_SIZE):
        pygame.draw.line(screen, colors[current_palette][4], (0, y),(x_val, y))

    #draw score
    score_text = game_font.render(f"{apple_eaten}", True, (255,255,255))
    score_text.set_alpha(128)
    text_rect = score_text.get_rect()
    text_rect.center = (half_x, half_y)
    screen.blit(score_text, text_rect)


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
    global apples, apple_eaten
    global snake, grow
    global direction, next_direction
    snake = [[GRID_WIDTH // 2 * CEL_SIZE, GRID_HEIGHT // 2 * CEL_SIZE]]
    apples = [spawn_apple()]; apple_eaten = 0
    direction = ""
    next_direction = ""
    grow = False

#starting on the main menu
game_event = "m"

#useful for pause menu
event_history = []

while running:

    #main menu
    if game_event == "m":

        screen.fill(colors[current_palette][0])

        #settings button + text
        settingrect = pygame.Rect((half_x), (half_y), 150, 40)
        settingrect.center = (half_x,half_y + 130)
        pygame.draw.rect(screen, colors[current_palette][4], settingrect)
        settingstext = subtitle.render("Settings", True, (255, 255, 255))
        text_display(settingstext, half_x, half_y + 130)

        title_text = title.render("Snake", True, (255, 255, 255))
        text_display(title_text, half_x, half_y)

        sub_text = subtitle.render("Press ENTER to start", True, (255,255,255))
        text_display(sub_text, half_x, half_y + 50)

        esc_text = subtitle.render("ESC to exit", True, (255,255,255))
        text_display(esc_text, half_x, half_y + 75)


        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN: event_history.append(game_event); game_event = "g"
                if event.key == pygame.K_ESCAPE: running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if settingrect.collidepoint(event.pos): event_history.append(game_event); game_event = "s"

        pygame.display.flip()
    
    #settings
    if game_event == "s":
        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE: 
                    if event_history: game_event = event_history.pop()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if color_rect.collidepoint(event.pos): event_history.append(game_event); game_event = "c"
                if res_720.collidepoint(event.pos): change_resolution(1280,720)
                if res_1080.collidepoint(event.pos): change_resolution(1920,1080)
                if res_600.collidepoint(event.pos): change_resolution(800,600)
        #color wheel for button
        if event.type == CVAR:
            num+=1; 
            if num > len(colors): num = 1
            color = colors[num][1]

        screen.fill(colors[current_palette][0])

        title_text = title.render("Settings", True, (255,255,255))
        text_display(title_text, 200, 60)

        sub_text = subtitle.render("Press ESC to go back", True, (255,255,255))
        text_display(sub_text, 200, 100)

        color_text = subtitle.render("Color Menu", True, (0,0,0))
        color_text_rect = color_text.get_rect()
        color_text_rect.center = (200, 300)
        color_rect = pygame.Rect(0,0, 170,40); color_rect.center = (color_text_rect.centerx, color_text_rect.centery)
        pygame.draw.rect(screen, color, color_rect)
        screen.blit(color_text, color_text_rect)


        res_text = subtitle.render("Resolution:", True, (255,255,255))
        text_display(res_text, 200, 200)
        res_720 = button("1280 x 720", 350,200, 74,74,74, 10)
        res_1080 = button("1920 x 1080", 500,200, 74,74,74, 10)
        res_600 = button("800 x 600", 650,200, 74,74,74, 10)

        pygame.display.flip()

    #color menu
    elif game_event == "c":
        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if event_history: game_event = event_history.pop()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if default.collidepoint(event.pos): current_palette = 1
                if black.collidepoint(event.pos): current_palette = 2
                if blue.collidepoint(event.pos): current_palette = 3
                if red.collidepoint(event.pos): current_palette = 4
                if yellow.collidepoint(event.pos): current_palette = 5
                if purple.collidepoint(event.pos): current_palette = 6
                if ocean.collidepoint(event.pos): current_palette = 7
                if sakura.collidepoint(event.pos): current_palette = 8
                if toxic.collidepoint(event.pos): current_palette = 9
                if sunset.collidepoint(event.pos): current_palette = 10
                if arctic.collidepoint(event.pos): current_palette = 11
                if mint.collidepoint(event.pos): current_palette = 12
                if neon.collidepoint(event.pos): current_palette = 13
                if white.collidepoint(event.pos): current_palette = 14

        screen.fill(colors[current_palette][0])

        title_text = title.render("Color Menu", True, (255, 255, 255))
        text_display(title_text, 200, 60)

        sub_text = subtitle.render("Press ESC to go back", True, (255,255,255))
        text_display(sub_text, 200, 100)

        default = button("default", 100,150, 74,74,74)
        black = button("black", 100,200, 0,0,0)
        blue = button("blue", 100,250, 35,55,85)
        red = button("red", 100,300, 75,35,40)
        yellow = button("yellow", 100,350, 75,65,35)
        purple = button("purple", 100,400, 65,40,85)
        ocean = button("ocean", 100,450, 25,75,85)
        sakura = button("sakura", 100,500, 90,45,70)
        toxic = button("toxic", 100,550, 45,75,35)
        sunset = button("sunset", 250,150, 95,45,45)
        arctic = button("arctic", 250,200, 40,70,100)
        mint = button("mint", 250,250, 40,85,70)
        neon = button("neon", 250,300, 55,35,85)
        white = button("white", 250, 300, 205, 205, 205)
        
        pygame.display.flip()

    #game
    elif game_event == "g":
        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False
                
            #key events for direction and pause menu
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE: game_event = "p"; continue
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

        draw_game()

        pygame.display.flip()
        clock.tick(60)

    #pause menu
    elif game_event == "p":
        for event in pygame.event.get():
            if event.type == pygame.QUIT: running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE: game_event = "g"; pygame.event.clear(MOVE)
                if event.key == pygame.K_s: event_history.append(game_event); game_event = "s"

        #drawing game
        draw_game()

        #pause overlay (the blur/darkening effect)
        overlay = pygame.Surface((x_val, y_val))
        overlay.set_alpha(150)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        #text
        pause_text = title.render("PAUSED", True, (255, 255, 255))
        text_display(pause_text, half_x, half_y - 30)

        resume_text = subtitle.render("Press ESC to resume", True, (255, 255, 255))
        text_display(resume_text, half_x, half_y + 20)

        st_text = subtitle.render("Press S for settings", True, (255,255,255))
        text_display(st_text, half_x,half_y + 40)

        pygame.display.flip()
    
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

        res_text = subtitle.render("Press ENTER to restart", True, (255,255,255))
        text_display(res_text, half_x, half_y + 50)

        m_text = subtitle.render("Press M for the main menu", True, (255,255,255))
        text_display(m_text, half_x, half_y + 70)

        esc_text = subtitle.render("Press ESC to exit", True, (255,255,255))
        text_display(esc_text, half_x, half_y + 90)

        pygame.display.flip()

pygame.quit()