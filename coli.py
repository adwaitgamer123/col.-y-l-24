import pygame
import random

pygame.init()
#bg = pygame.transform.scale(pygame.image.load("path_between_green_grass_in_blur_trees_background_4k_hd_nature.jpg"),(500,400))
font = pygame.font.SysFont("Times New Roman",72)
class sprite(pygame.sprite.Sprite):
    def __init__(self,colour,width,hight):
        super().__init__()
        self.image = pygame.Surface([width,hight])
        self.image.fill(colour)
        pygame.draw.rect(self.image,colour,pygame.Rect(0,0,width,hight))
        self.rect = self.image.get_rect()
    def move(self,x,y):
      self.rect.x = max(min(self.rect.x + x,500 - self.rect.width),0)
      self.rect.y = max(min(self.rect.y + y,400 - self.rect.height),0)   
all_sprites_list = pygame.sprite.Group()

# Instantiate the sprite

sp1 = sprite(pygame.Color("WHITE"), 20, 30)

# Randomly position the sprite

sp1.rect.x = random.randint(0, 480)

sp1.rect.y = random.randint(0, 370)

# Add the sprite to the group

all_sprites_list.add(sp1)
sp2 = sprite(pygame.Color("RED"), 20, 30)

# Randomly position the sprite

sp2.rect.x = random.randint(0, 480)

sp2.rect.y = random.randint(0, 370)

# Add the sprite to the group

all_sprites_list.add(sp2)
win = False
# Create the game window

screen = pygame.display.set_mode((500, 400))

# Set the window title

pygame.display.set_caption("Colorful Bounce")

# Set the initial background color

bg_color = pygame.Color("Blue")

# Apply the background color

screen.fill(bg_color)

# Game loop control flag

exit = False



clock = pygame.time.Clock()



while not exit:
# screen.blit(bg,(0,0))
 screen.fill((0,0,0))
 if not win:
   keys = pygame.key.get_pressed()
   x = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT])* 5
   y = (keys[pygame.K_DOWN] - keys[pygame.K_UP])* 5
   sp1.move(x,y)
   if sp1.rect.colliderect(sp2.rect):
     all_sprites_list.remove(sp2)
     win = True
 if win:
   t = font.render("You Win!!",True,pygame.Color("white"))
   screen.blit(t,(250,200))

  


 for event in pygame.event.get():



  if event.type == pygame.QUIT:

   exit = True


 all_sprites_list.update()






 all_sprites_list.draw(screen)


 pygame.display.flip()


 clock.tick(240)



pygame.quit()
            

