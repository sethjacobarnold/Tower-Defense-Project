import pygame
import sys
from pygame.math import Vector2

pygame.init()

clock = pygame.time.Clock()

screenWidth = 1024
screenHeight = 896
screen = pygame.display.set_mode((screenWidth, screenHeight))
pygame.display.set_caption("Siege Breaker")
background = pygame.image.load("Background.png").convert_alpha()

# Enemies
class Enemy(pygame.sprite.Sprite):
    def __init__(self, waypoints, image):
        pygame.sprite.Sprite.__init__(self)
        self.waypoints = waypoints
        self.position = Vector2(waypoints[0])
        self.targetWaypoint = 1
        self.speed = 2
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = self.position

    def update(self):
        self.move()

    def move(self):
        # Move the enemy towards the next waypoint
        if self.targetWaypoint < len(self.waypoints):
            self.targetPosition = Vector2(self.waypoints[self.targetWaypoint])
            self.movement = self.targetPosition - self.position
        else:
            self.kill()  
       
        # Calculate the distance to the target waypoint
        distance = self.movement.length()
       
        if distance >= self.speed:
            # Move the enemy towards the target waypoint
            self.position += self.movement.normalize() * self.speed
        else:
            if distance != 0:
                # Move the enemy to the target waypoint and update the target waypoint index
                self.position += self.movement.normalize() * distance
            self.targetWaypoint += 1

        # Update the enemy's position
        self.rect.center = self.position

# Enemy sprites
zombieSprite = pygame.image.load("Zombie.png").convert_alpha()

class Tower(pygame.sprite.Sprite):
    def __init__(self, image, tileX, tileY):
        pygame.sprite.Sprite.__init__(self)
        self.tileX = tileX
        self.tileY = tileY
        self.x = self.tileX * 64
        self.y = self.tileY * 64
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.center = (self.x + 32, self.y + 32)

# Tower sprites
soldierSprite = pygame.image.load("Soldier.png").convert_alpha()

# Create tower
def createTower(mousePosition):
    tileX = mousePosition[0] // 64
    tileY = mousePosition[1] // 64
    soldier = Tower(soldierSprite, tileX, tileY)
    towerGroup.add(soldier)

# Create groups
enemyGroup = pygame.sprite.Group()
towerGroup = pygame.sprite.Group()

# Create waypoints
waypoints = [
    (32, 352),
    (96, 352),
    (96, 800),
    (224, 800),
    (224, 224),
    (160, 224),
    (160, 96),
    (608, 96),
    (608, 288),
    (480, 288),
    (480, 480),
    (416, 480),
    (416, 608),
    (352, 608),
    (352, 736),
    (480, 736),
    (480, 800),
    (608, 800),
    (608, 480),
    (674, 480),
    (674, 352),
    (738, 352),
    (738, 96),
    (928, 96),
    (928, 288),
    (864, 288),
    (864, 480),
    (1024, 480)
]

zombie = Enemy(waypoints, zombieSprite)
enemyGroup.add(zombie)

# Main game loop
run = True
while run:
   
    clock.tick(60)
    screen.fill((0, 0, 0))
    screen.blit(background, (0, 0))

    # Move enemies
    enemyGroup.update()

    # Draw groups
    enemyGroup.draw(screen)
    towerGroup.draw(screen)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mousePosition = pygame.mouse.get_pos()
            createTower(mousePosition)
        
    # Update the display
    pygame.display.flip()

pygame.quit()
sys.exit()