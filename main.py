import pygame
import sys
import random

pygame.init()

# Screen
WIDTH = 600
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Fonts
title_font = pygame.font.SysFont("arial", 36)
score_font = pygame.font.SysFont("arial", 28)
game_font = pygame.font.SysFont("arial", 40)

snake_size = 20

clock = pygame.time.Clock()

# RESET GAME
def reset_game():
    global snake_x, snake_y, move_x, move_y
    global snake_body, snake_length
    global food_x, food_y
    global score, game_over

    snake_x = 100
    snake_y = 100
    move_x = 0
    move_y = 0

    snake_body = []
    snake_length = 1

    food_x = random.randrange(0, WIDTH - snake_size, snake_size)
    food_y = random.randrange(0, HEIGHT - snake_size, snake_size)

    score = 0
    game_over = False


# INITIAL VALUES
snake_x = 100
snake_y = 100
move_x = 0
move_y = 0

snake_body = []
snake_length = 1

food_x = random.randrange(0, WIDTH - snake_size, snake_size)
food_y = random.randrange(0, HEIGHT - snake_size, snake_size)

score = 0
game_over = False


# 🟢 SPEED FUNCTION (NEW IMPORTANT PART)
def get_speed(score):
    if score < 5:
        return 7
    elif score < 10:
        return 9
    elif score < 15:
        return 11
    elif score < 20:
        return 13
    else:
        return 15


running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if game_over and event.key == pygame.K_r:
                reset_game()

            if game_over and event.key == pygame.K_q:
                running = False

            if not game_over:

                if event.key == pygame.K_LEFT and move_x == 0:
                    move_x = -snake_size
                    move_y = 0

                if event.key == pygame.K_RIGHT and move_x == 0:
                    move_x = snake_size
                    move_y = 0

                if event.key == pygame.K_UP and move_y == 0:
                    move_y = -snake_size
                    move_x = 0

                if event.key == pygame.K_DOWN and move_y == 0:
                    move_y = snake_size
                    move_x = 0

    # GAME LOGIC
    if not game_over:

        snake_x += move_x
        snake_y += move_y

        # WALL COLLISION
        if snake_x < 0 or snake_x >= WIDTH or snake_y < 0 or snake_y >= HEIGHT:
            game_over = True

        head = [snake_x, snake_y]
        snake_body.append(head)

        if len(snake_body) > snake_length:
            del snake_body[0]

        # SELF COLLISION
        for segment in snake_body[:-1]:
            if segment == head:
                game_over = True

        # FOOD COLLISION
        if snake_x == food_x and snake_y == food_y:
            food_x = random.randrange(0, WIDTH - snake_size, snake_size)
            food_y = random.randrange(0, HEIGHT - snake_size, snake_size)

            snake_length += 1
            score += 1

    # DRAWING
    screen.fill((0, 0, 0))

    # TITLE
    title = title_font.render("SNAKE GAME", True, (0, 255, 0))
    screen.blit(title, (WIDTH//2 - 100, 10))

    # SCORE
    pygame.draw.rect(screen, (50, 50, 50), (10, 60, 150, 40))
    score_text = score_font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (20, 68))

    # FOOD
    pygame.draw.rect(screen, (255, 0, 0), (food_x, food_y, snake_size, snake_size))

    # SNAKE
    for segment in snake_body:
        pygame.draw.rect(screen, (0, 255, 0), (segment[0], segment[1], snake_size, snake_size))

    # GAME OVER
    if game_over:
        text1 = game_font.render("GAME OVER", True, (255, 0, 0))
        text2 = score_font.render("Press R to Restart", True, (255, 255, 255))
        text3 = score_font.render("Press Q to Quit", True, (255, 255, 255))

        screen.blit(text1, (WIDTH//2 - 120, HEIGHT//2 - 60))
        screen.blit(text2, (WIDTH//2 - 150, HEIGHT//2))
        screen.blit(text3, (WIDTH//2 - 130, HEIGHT//2 + 40))

    pygame.display.update()

    # 🟢 DYNAMIC LEVEL SPEED
    clock.tick(get_speed(score))

pygame.quit()
sys.exit()