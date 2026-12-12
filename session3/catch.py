import random
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 48)

paddle = pygame.Rect(350, 560, 100, 20)
ball_x = random.randint(20, WIDTH - 20)
ball_y = 0
speed = 5
score = 0

running = True
while running:
    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. UPDATE
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        paddle.x -= 8
    if keys[pygame.K_RIGHT]:
        paddle.x += 8
    paddle.clamp_ip(screen.get_rect())   # keep paddle on screen

    ball_y += speed
    ball = pygame.Rect(ball_x - 15, ball_y - 15, 30, 30)

    if ball.colliderect(paddle):         # caught it
        score += 1
        speed += 0.5
        ball_x, ball_y = random.randint(20, WIDTH - 20), 0
    elif ball_y > HEIGHT:                # missed it
        score = 0
        speed = 5
        ball_x, ball_y = random.randint(20, WIDTH - 20), 0

    # 3. DRAW
    screen.fill((20, 20, 40))
    pygame.draw.circle(screen, (255, 220, 0), (ball_x, int(ball_y)), 15)
    pygame.draw.rect(screen, (240, 240, 240), paddle)
    screen.blit(font.render(f"Score: {score}", True, (255, 255, 255)), (10, 10))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()