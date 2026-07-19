import pygame
import random

pygame.init()

SCCE = pygame.USEREVENT + 1
BCCE = pygame.USEREVENT + 2

BLUE = pygame.Color("blue")
LIGHTBLUE = pygame.Color("lightblue")
DARKBLUE = pygame.Color("darkblue")

YELLOW = pygame.Color("yellow")
GREEN = pygame.Color("green")
RED = pygame.Color("red")
ORANGE = pygame.Color("orange")

class Sprite(pygame.sprite.Sprite):

    def __init__(self, color, height, width):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-2, 2]), random.choice([-2, 2])]

    def update(self):
        self.rect.x += self.velocity[0]
        self.rect.y += self.velocity[1]
        boundary_hit = False
        
        if self.rect.left <= 0:
            self.rect.left = 0
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True
        elif self.rect.right >= 500:
            self.rect.right = 500
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True
            
        if self.rect.top <= 0:
            self.rect.top = 0
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True
        elif self.rect.bottom >= 400:
            self.rect.bottom = 400
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True
            
        if boundary_hit:
            pygame.event.post(pygame.event.Event(SCCE))
            pygame.event.post(pygame.event.Event(BCCE))

    def change_color(self):
        self.image.fill(random.choice([YELLOW, GREEN, RED, ORANGE]))

def change_background_color():
    global bg_color 
    bg_color = random.choice([BLUE, LIGHTBLUE, DARKBLUE])

all_sprites_list = pygame.sprite.Group()

for i in range(3):
    start_color = random.choice([YELLOW, GREEN, RED, ORANGE])
    sprite = Sprite(start_color, 20, 30)
    sprite.rect.x = random.randint(10, 460)
    sprite.rect.y = random.randint(10, 360)
    all_sprites_list.add(sprite)

screen = pygame.display.set_mode((500, 400))
pygame.display.set_caption("MULTIPLE BOUNCING BOUNDARY SPRITES")
bg_color = BLUE
screen.fill(bg_color)

exit_game = False
clock = pygame.time.Clock()

while not exit_game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit_game = True
        elif event.type == SCCE:
            for sprite in all_sprites_list:
                sprite.change_color()
        elif event.type == BCCE:
            change_background_color()           

    all_sprites_list.update()
    screen.fill(bg_color)
    all_sprites_list.draw(screen)
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()