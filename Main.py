import pygame
import sys

pygame.init()

clock = pygame.time.Clock()

screenWidth = 1024
screenHeight = 896
screen = pygame.display.set_mode((screenWidth,screenHeight))
pygame.display.set_caption("Tower Defense")
background = pygame.image.load("Background.png")

# Player settings
health = 100
money = 350
wave = 1

# Zombie settings
zombieWidth = 32
zombieHeight = 32
zombieSpeed = 16
zombieHealth = 4
zombies = []

# Goblin settings
goblinWidth = 16
goblinHeight = 16
goblinSpeed = 32
goblinHealth = 3
goblins = []

# Brute settings
bruteWidth = 48
bruteHeight = 48
bruteSpeed = 8
bruteHealth = 10
brutes = []

# Soldier settings
soldierWidth = 45
soldierHeight = 45
soldierPrice = 200
soldierDamage = 5
soldierFirerate = 0.8
soldierRange = 160

# Shotgunner settings
shotgunnerWidth = 45
shotgunnerHeight = 45
shotgunnerPrice = 250
shotgunnerDamage = 20
shotgunnerFirerate = 0.5
shotgunnerRange = 128

# Wave settings
wave = 1

# Main game loop
run = True
while run:
    
    clock.tick(60)
    screen.fill((0,0,0))
    screen.blit(background,(0,0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    # Update the display
    pygame.display.update()

pygame.quit()
sys.exit()