import pygame
import sys

# Initialize pygame
pygame.init()

# Screen size
width, height = 600, 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Animated Circle with Keyboard Control")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

# Circle properties
x = width // 2
y = height // 2
radius = 30
speed = 5

clock = pygame.time.Clock()

# Game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Key interaction
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        x -= speed
    if keys[pygame.K_RIGHT]:
        x += speed
    if keys[pygame.K_UP]:
        y -= speed
    if keys[pygame.K_DOWN]:
        y += speed

    # Fill background
    screen.fill(WHITE)

    # Draw animated circle
    pygame.draw.circle(screen, BLUE, (x, y), radius)

    # Update screen
    pygame.display.update()

    # Control animation speed
    clock.tick(60)