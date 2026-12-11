import pygame
import sys

# Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Platformer")
clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
BLUE = (50, 120, 255)
GREEN = (50, 200, 80)

# Player properties
player = pygame.Rect(100, 400, 40, 50)
vel_y = 0
speed = 5
jump_power = -15
gravity = 0.8
on_ground = False

# Level platforms (x, y, width, height)
platforms = [
    pygame.Rect(0, 550, 800, 50),    # Floor
    pygame.Rect(200, 430, 150, 20),  # Low platform
    pygame.Rect(450, 320, 150, 20),  # Mid platform
    pygame.Rect(200, 210, 150, 20)   # High platform
]

# Main Game Loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Horizontal Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        player.x -= speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player.x += speed

    # Jumping
    if (keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]) and on_ground:
        vel_y = jump_power
        on_ground = False

    # Apply Gravity
    vel_y += gravity
    player.y += vel_y
    on_ground = False

    # Platform Collision (Landing)
    for plat in platforms:
        if player.colliderect(plat) and vel_y > 0:
            # Snap player to the top of the platform
            if player.bottom - vel_y <= plat.top + 10:
                player.bottom = plat.top
                vel_y = 0
                on_ground = True

    # Draw everything
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, player)
    for plat in platforms:
        pygame.draw.rect(screen, GREEN, plat)

    pygame.display.flip()
    clock.tick(60)
