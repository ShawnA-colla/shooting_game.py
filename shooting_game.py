
import sys
import random

import pygame
pygame.init()
WIDTH = 800
HEIGHT = 600
display = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Shooting Game")
clock = pygame.time.Clock()
player = pygame.Rect(WIDTH // 2 - 50, HEIGHT - 60, 100, 25)
enemy = pygame.Rect(random.randint(100, WIDTH - 100), 50, 100, 25)
bullet=[]
hit=pygame.mixer.Sound(r"E:\python\pygame\games\hit.mp3")
shot=pygame.mixer.Sound(r"E:\python\pygame\games\gun_shot.mp3")
game_over_sound=pygame.mixer.Sound(r"E:\python\pygame\games\game_over.mp3")
win=pygame.mixer.Sound(r"E:\python\pygame\games\winner_sound.mp3")
game_over_sound.set_volume(0.5)
win.set_volume(0.5)
hit.set_volume(0.3)
shot.set_volume(0.5)
player_speed = 5
player_change = 0
score = 0
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
while True:
    clock.tick(60)
    enemy.y += 2
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player_change = -player_speed
            
            elif event.key == pygame.K_RIGHT:
                player_change = player_speed
            elif event.key == pygame.K_SPACE:
                bullet.append(pygame.Rect(player.centerx - 5, player.top, 10, 20))
                shot.play()
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                player_change = 0
    player.x += player_change
    if player.left < 0:
        player.left = 0
    if player.right > WIDTH:
        player.right = WIDTH
    if enemy.top > HEIGHT:
        enemy.y = 0
        enemy.x = random.randint(100, WIDTH - 100)
        score -= 5
    if player.colliderect(enemy):
        game_over_sound.play()
        display.fill(BLACK)
        font = pygame.font.SysFont(None, 72)
        text = font.render("Game Over!", True, RED)
        display.blit(text, (WIDTH // 2 ,HEIGHT // 2 ))
        pygame.display.update()
        pygame.time.delay(3000)
        pygame.quit()
        sys.exit()
    display.fill(WHITE)
    pygame.draw.rect(display, BLUE, player)
    pygame.draw.rect(display, RED, enemy)
    if score >= 100:
        display.fill(BLACK)
        font = pygame.font.SysFont(None, 72)
        text = font.render("You Win!", True, GREEN)
        pygame.time.delay(2000)
        win.play()
        display.blit(text, (275 , 300))
        pygame.display.update()
        pygame.time.delay(6000)
        pygame.quit()
        sys.exit()
    if score < 0:
        display.fill(BLACK)
        font = pygame.font.SysFont(None, 72)
        text = font.render("Game Over!", True, RED)
        display.blit(text, (WIDTH // 2 ,HEIGHT // 2 ))
        pygame.display.update()
        pygame.time.delay(3000)
        pygame.quit()
        sys.exit()
    for b in bullet:
        b.y -= 5
        pygame.draw.rect(display, BLACK, b)
        if b.colliderect(enemy):
            hit.play()
            enemy.y = 0
            enemy.x = random.randint(100, WIDTH - 100)
            bullet.remove(b)
            score += 5
        elif b.top < 0:
            bullet.remove(b)
            score-=5
    font = pygame.font.SysFont(None, 36)
    text = font.render(f"Score: {score}", True, BLACK)
    display.blit(text, (0, 0))
    pygame.display.update()
pygame.quit()
