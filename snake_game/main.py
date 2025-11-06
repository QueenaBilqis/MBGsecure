import pygame
#------------- Add code below --------------
import sys
#------- Add code below -------
import random
#--------- add code below --------
import time
check_errors = pygame.init()
frame_size_x = 720
frame_size_y = 480
pygame.display.set_caption('Snake Game')
game_window = pygame.display.set_mode((frame_size_x, frame_size_y))
fps_controller = pygame.time.Clock()
#----------- Add code below -----------
direction = 'RIGHT'
change_to = direction
score = 0
#------------------------- add code below -----------------------
snake_pos = [100,50]
snake_body = [[100,50],[90,50],[80,50]]
apple_pos = [random.randrange(1, (frame_size_x//10)) * 10, random.randrange(1, (frame_size_y//10)) * 10]
apple_spawn = True
white = pygame.Color(255,255,255)
#-------- Add code below ----------
black = pygame.Color(0,0,0)
def game_over():
    my_font = pygame.font.SysFont('Arial', 90)
    game_over_surface = my_font.render('YOU DIED', True, RED)
    game_over_rect = game_over_surface.get_rect()
    game_over_rect.midtop = (360, 120)
    game_window.fill(black)
    game_window.blit(game_over_surface, game_over_rect)
    pygame.display.flip()
    time.sleep(3)
    pygame.quit()
    sys.exit()
while True:
    #------- Add code below -------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
            #--------------- Add code below --------------
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP :
                change_to = 'UP'
            if event.key == pygame.K_DOWN :
                change_to = 'DOWN'
            if event.key == pygame.K_LEFT :
                change_to = 'LEFT'
            if event.key == pygame.K_RIGHT:
                change_to = 'RIGHT'
            if event.key == pygame.K_ESCAPE:
               pygame.event.post(pygame.event.Event(pygame.QUIT))
    game_window.fill(white)
    if change_to == 'UP' and direction != 'DOWN':
        direction = 'UP'
    if change_to == 'DOWN' and direction != 'UP':
        direction = 'DOWN'
    if change_to == 'LEFT' and direction != 'RIGHT':
        direction = 'LEFT'
    if change_to == 'RIGHT' and direction != 'LEFT':
        direction = 'RIGHT'
    #---------- Add code below ---------
    if direction == 'UP':
        snake_pos[1] -= 10
    if direction == 'DOWN':
        snake_pos[1] += 10
    if direction == 'LEFT':
        snake_pos[0] -= 10
    if direction == 'RIGHT':
        snake_pos[0] += 10
    print(change_to)
    #------------- Add code below -------------
    snake_body.insert(0, list(snake_pos))
    #-------------- add code below -----------------
    if snake_pos[0] == apple_pos[0] and snake_pos[1] == apple_pos[1]:
        score += 1
        apple_spawn = False
    else:
        snake_body.pop()
    GREEN = (0, 255, 0)
    RED = (255, 0, 0)
    for pos in snake_body:
        pygame.draw.rect(game_window,GREEN , pygame.Rect(pos[0], pos[1], 10, 10))
#----------------------- Add code below -----------------------
    if not apple_spawn:
        apple_pos = [random.randrange(1, (frame_size_x//10)) * 10, random.randrange(1, (frame_size_y//10)) * 10]
    apple_spawn = True
    pygame.draw.rect(game_window, RED, pygame.Rect(apple_pos[0], apple_pos[1], 10, 10)) 
    if snake_pos[0] < 0 or snake_pos[0] > frame_size_x-10:
        game_over()
    if snake_pos[1] < 0 or snake_pos[1] > frame_size_y-10:
        game_over()
    for block in snake_body[1:]:
        if snake_pos[0] == block[0] and snake_pos[1] == block[1]:
            game_over()

#----------------------- Add code below -----------------------
    score_font = pygame.font.SysFont('Arial', 20)
    score_surface = score_font.render('Score : ' + str(score), True, black)
    score_rect = score_surface.get_rect()
    score_rect.midtop = (72, 15)
    game_window.blit(score_surface, score_rect)
    pygame.display.update()
    #------------ add code below ------------
    fps_controller.tick(10)
    pygame.display.update()