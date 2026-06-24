import pygame
import random

pygame.init()

# Screen Size
width = 600
height = 400

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Snake Game")

# Snake
snake_x = 300
snake_y = 200
snake_size = 20

snake_speed_x = 0
snake_speed_y = 0

# Food
food_x = random.randint(50, 550)
food_y = random.randint(50, 350)

# Score
score = 0
font = pygame.font.SysFont(None, 35)

# Snake Body
snake_list = []
snake_length = 1

clock = pygame.time.Clock()

running = True

while running:

    clock.tick(15)

    screen.fill((50, 50, 50))

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_LEFT:
                snake_speed_x = -10
                snake_speed_y = 0

            elif event.key == pygame.K_RIGHT:
                snake_speed_x = 10
                snake_speed_y = 0

            elif event.key == pygame.K_UP:
                snake_speed_y = -10
                snake_speed_x = 0

            elif event.key == pygame.K_DOWN:
                snake_speed_y = 10
                snake_speed_x = 0

    snake_x += snake_speed_x
    snake_y += snake_speed_y

    # Wall Collision
    if snake_x < 0 or snake_x > width:
        running = False

    if snake_y < 0 or snake_y > height:
        running = False

    # Food Draw
    pygame.draw.rect(screen, (255, 0, 0), [food_x, food_y, 20, 20])

    # Food Collision
    if abs(snake_x - food_x) < 20 and abs(snake_y - food_y) < 20:
        food_x = random.randint(50, 550)
        food_y = random.randint(50, 350)

        score += 10
        snake_length += 1

    # Snake Body
    snake_head = [snake_x, snake_y]
    snake_list.append(snake_head)

    if len(snake_list) > snake_length:
        del snake_list[0]

    # Self Collision
    for segment in snake_list[:-1]:
        if segment == snake_head:
            running = False

    # Draw Snake
    for segment in snake_list:
        pygame.draw.rect(
            screen,
            ((128, 0, 128)),
            [segment[0], segment[1], snake_size, snake_size]
        )

    # Score Display
    score_text = font.render(
        "Score: " + str(score),
        True,
        (255, 255, 255)
    )
    screen.blit(score_text, (10, 10))

    pygame.display.update()

pygame.quit()