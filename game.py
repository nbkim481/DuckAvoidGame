#setup
import pygame, sys
import random
pygame.init()
pygame.font.init()

size = width,height = 1000,700
screen = pygame.display.set_mode(size)
pygame.display.set_caption('Crossy Road')


#bg setup
bgTexture = pygame.image.load("grass.png")
bgTexture = pygame.transform.scale(bgTexture, [1000,700])
bg = bgTexture.get_rect()
bg.center = (500, 350)


# water setup
waterTexture = pygame.image.load("water.png")
waterTexture = pygame.transform.scale(waterTexture, [1000,700])
water = waterTexture.get_rect()
water.center = (500, 350)
water_mask = pygame.mask.from_surface(waterTexture)  # Create mask for water

#non masked water setup
# water = pygame.image.load("water.png")
# water = pygame.transform.scale(water, [1000,700])

#draw a circle
#screen.fill((255,255,255))
#blue = (6,13,200)
#pygame.draw.circle(screen, blue, (200, 374), 50, 1)

# Mallard setup
mallardTexture = pygame.image.load("mallard.png")
mallardTexture = pygame.transform.scale(mallardTexture, [40, 60])
mallard = mallardTexture.get_rect()
mallard.center = (600, 250)
mallard_mask = pygame.mask.from_surface(mallardTexture)  # Create mask for mallard

# Crab setup
crabTexture = pygame.image.load("crab.png")
crabTexture = pygame.transform.scale(crabTexture, [40, 60])
crab = crabTexture.get_rect()
crab.center = (10, 250)
crab_mask = pygame.mask.from_surface(crabTexture)  # Create mask for mallard

# Police setup
policeTexture = pygame.image.load("policecar.png")
policeTexture = pygame.transform.scale(policeTexture, [150, 90])
police = policeTexture.get_rect()
police.center = (0, 142)
police_mask = pygame.mask.from_surface(policeTexture)  # Create mask for police

#make text
font = pygame.font.SysFont('Comic Sans MS', 32)
text = font.render('Avoid the Car and the Crab!!', True, (255,255,255))
textRect = text.get_rect()
textRect.center = (400, 200)


alive = True
#keep the window goin!
while alive:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

    screen.blit(bgTexture, (0,0))
    screen.blit(waterTexture, (0,0))
        #make mallard schmoove
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        mallard = mallard.move([0,-2.5])
    if keys[pygame.K_DOWN]:
        mallard = mallard.move([0,2.5])
    if keys[pygame.K_RIGHT]:
        mallard = mallard.move([2.5,0])
    if keys[pygame.K_LEFT]:
        mallard = mallard.move([-2.5,0])
      
    #put sprites and text on screen
    screen.blit(mallardTexture, mallard)
    screen.blit(policeTexture, police)
    screen.blit(crabTexture, crab)

    #police car moves
    police = police.move([2,0])
    if police.left > 1000:
        police.right = 0
        police.top = random.randint(0,700)

    
    #put instructions on screen
    screen.blit(text, textRect)

    #make sure mallard cant escape
    if mallard.top < 0:
        mallard.top = 1
    if mallard.bottom > 700:
        mallard.bottom = 700

    #make crab chase duck
    if mallard.top < crab.top:
        crab = crab.move([0,-1])
    if mallard.top > crab.top:
        crab = crab.move([0,1])
    if mallard.right > crab.right:
        crab = crab.move([1,0])
    if mallard.right < crab.right:
        crab = crab.move([-1,0])
  
    #mallard dead D:
    if mallard.colliderect(police) or mallard.colliderect(crab):
        alive = False

    offset = (water.left - mallard.left, water.top - mallard.top)
    if mallard_mask.overlap(water_mask, offset):
        alive = False  # End game if collision occurs

    #check if mask is in right place
    # mask_surface = bg_mask.to_surface(setcolor=(255, 0, 0, 255), unsetcolor=(0, 0, 0, 0))
    # screen.blit(mask_surface, water)

    pygame.display.flip()

sys.exit()