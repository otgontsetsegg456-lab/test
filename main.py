import pygame
import random
pygame. init()
win = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Run From Giant")
clock = pygame. time.Clock( )
player =pygame.Rect(400,300,50,50)
giant = pygame.Rect(100,100, 80,80)
player_speed = 3
giant_speed = 1
bonus_list = []
score=0

for i in range(5):
  bonus= pygame.Rect(random.randint(0, 800), random.randint(0, 600), 20, 20)
  bonus_list.append( bonus)
running = True
while running:
  clock.tick(60)
  win.fill((255, 255, 255))
  for event in pygame.event.get():

    if event.type == pygame. QUIT:
      running = False
  keys = pygame. key. get_pressed()
  if (keys[pygame.K_LEFT] ) :
    player.x -= player_speed
  if (keys[pygame.K_RIGHT] ) :
    player.x += player_speed
  if (keys[pygame.K_UP]):
    player.y -= player_speed
  if (keys[pygame.K_DOWN]): 
    player.y += player_speed
  if giant.x < player.x:
    giant.x += giant_speed
  if giant.x > player.x:
    giant.x -= giant_speed
  if giant.y < player.y:
    giant.y += giant_speed
  if giant.y > player.y:
    giant.y -= giant_speed
  for bonus in bonus_list:
    pygame.draw.rect(win, (0, 255, 0), bonus) 
    if player.colliderect(bonus):
      bonus_list.remove(bonus)
      score += 1

  if len(bonus_list)==0:
    font = pygame.font.SysFont(None, 60)
    text = font.render("You Win!", True, (0, 0, 0))
    win.blit(text, (180, 260))
    pygame.display.update()
    pygame.time.delay(3000)
    running = False
  if player.colliderect(giant):
    font = pygame. font. SysFont(None, 60)
    text = font.render("Game Over!", True, (0, 0, 0))
    win.blit(text, (180, 260))
    pygame.display.update( )
    pygame. time.delay(3000)
    running = False
  pygame.draw.rect(win, (0,0, 255), player)
  pygame.draw.rect(win, (255, 0, 0), giant)
  pygame.display.update()
pygame.quit( )