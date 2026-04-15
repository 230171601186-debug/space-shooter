import pygame
import random

pygame.init()

# Screen
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter")

clock = pygame.time.Clock()

# Load images
player_img = pygame.image.load("assets/player.png").convert_alpha()
enemy_img = pygame.image.load("assets/enemy.png").convert_alpha()
bullet_img = pygame.image.load("assets/bullet.png").convert_alpha()
bg_img = pygame.image.load("assets/background.png").convert()

# Resize
player_img = pygame.transform.scale(player_img, (60, 60))
enemy_img = pygame.transform.scale(enemy_img, (50, 50))
bullet_img = pygame.transform.scale(bullet_img, (10, 20))
bg_img = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))

# Player
player_x = WIDTH // 2
player_y = HEIGHT - 80
player_speed = 6

# Bullets
bullets = []

# Enemies
enemies = []
for _ in range(5):
    enemies.append([
        random.randint(50, WIDTH-50),
        random.randint(-300, -50)
    ])

# Score
score = 0
font = pygame.font.SysFont("Arial", 28)

def draw_player():
    screen.blit(player_img, (player_x, player_y))

def draw_bullets():
    for bullet in bullets:
        screen.blit(bullet_img, (bullet[0], bullet[1]))

def draw_enemies():
    for enemy in enemies:
        screen.blit(enemy_img, (enemy[0], enemy[1]))

def show_score():
    text = font.render(f"Score: {score}", True, (255,255,255))
    screen.blit(text, (10, 10))

def game_over():
    big_font = pygame.font.SysFont("Arial", 60)
    text = big_font.render("GAME OVER", True, (255, 50, 50))
    screen.blit(text, (WIDTH//2 - 170, HEIGHT//2))
    pygame.display.update()
    pygame.time.wait(2000)
    pygame.quit()
    quit()

# Game loop
running = True
while running:
    screen.blit(bg_img, (0, 0))

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bullets.append([player_x + 25, player_y])

    # Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < WIDTH - 60:
        player_x += player_speed

    # Update bullets
    for bullet in bullets:
        bullet[1] -= 8
    bullets = [b for b in bullets if b[1] > 0]

    # Update enemies
    for enemy in enemies:
        enemy[1] += 3

        if enemy[1] > HEIGHT:
            enemy[0] = random.randint(50, WIDTH-50)
            enemy[1] = random.randint(-200, -50)

        # Collision with player
        if abs(enemy[0] - player_x) < 40 and abs(enemy[1] - player_y) < 40:
            game_over()

    # Bullet collision
    for bullet in bullets:
        for enemy in enemies:
            if abs(bullet[0] - enemy[0]) < 30 and abs(bullet[1] - enemy[1]) < 30:
                score += 1
                enemy[0] = random.randint(50, WIDTH-50)
                enemy[1] = random.randint(-200, -50)
                bullets.remove(bullet)
                break

    # Draw
    draw_player()
    draw_bullets()
    draw_enemies()
    show_score()

    pygame.display.update()
    clock.tick(60)

pygame.quit()