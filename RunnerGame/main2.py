import pygame
from random import randint


pygame.init()

# ---------------- SETTINGS ----------------
frame_size_x = 800
frame_size_y = 400
window_screen = pygame.display.set_mode((frame_size_x, frame_size_y))
pygame.display.set_caption("Running Game")

clock = pygame.time.Clock()
FPS = 60
font = pygame.font.Font("RunnerGame/gallery/fonts/Pixeltype.ttf", 32)

# ---------------- GAME VARIABLES ----------------
start_time = 0
final_score = 0
game_active = False
player_gravity = 0
score = 0
high_score = 0 
obstacle_rect_list = []

# ---------------- LOAD ASSETS ----------------
# Player
player_walk_1 = pygame.image.load("RunnerGame/gallery/sprites/player/Player.png").convert_alpha()
player_walk_2 = pygame.image.load("RunnerGame/gallery/sprites/player/Player2.png").convert_alpha()
player_walk = [player_walk_1, player_walk_2]
player_index = 0
player = player_walk[player_index]
player_jump = pygame.image.load("RunnerGame/gallery/sprites/player/Player3.png").convert_alpha()
player_rect = player.get_rect(midbottom=(80, 320))

# Sounds
jump_sound = pygame.mixer.Sound('RunnerGame/gallery/audio/jump.mp3')
game_over_sound = pygame.mixer.Sound('RunnerGame/gallery/audio/death.mp3')
back_sound = pygame.mixer.Sound('RunnerGame/gallery/audio/backsound.mp3')
back_sound.play(loops=-1)
back_sound.set_volume(0.5)

# Background
skybox = pygame.image.load('RunnerGame/gallery/sprites/sky.png').convert()
ground = pygame.image.load('RunnerGame/gallery/sprites/Ground.png').convert()

# Enemies
enemy_frame1 = pygame.image.load("RunnerGame/gallery/sprites/enemies/Enemy.png").convert_alpha()
enemy_frame2 = pygame.image.load("RunnerGame/gallery/sprites/enemies/Enemy_2.png").convert_alpha()
enemy_frames = [enemy_frame1, enemy_frame2]
enemy_frame_index = 0
enemy = enemy_frames[enemy_frame_index]

enemy2_frame1 = pygame.image.load("RunnerGame/gallery/sprites/enemies/Enemy2.png").convert_alpha()
enemy2_frame2 = pygame.image.load("RunnerGame/gallery/sprites/enemies/Enemy2_2.png").convert_alpha()
enemy2_frames = [enemy2_frame1, enemy2_frame2]
enemy2_frame_index = 0
enemy2 = enemy2_frames[enemy2_frame_index]

# ---------------- TIMERS ----------------
OBSTACLE_TIMER = pygame.USEREVENT + 1
pygame.time.set_timer(OBSTACLE_TIMER, 1000)

enemy_animation_timer = pygame.USEREVENT + 2
pygame.time.set_timer(enemy_animation_timer, 200)

enemy2_animation_timer = pygame.USEREVENT + 3
pygame.time.set_timer(enemy2_animation_timer, 500)

# ---------------- FUNCTIONS ----------------

def display_score():
    """Display and return the current score."""
    current_time = int(pygame.time.get_ticks() / 1000) - start_time  # FIXED timing
    score_surf = font.render(f"{current_time}", False, "white")
    score_rect = score_surf.get_rect(center=(400, 50))
    window_screen.blit(score_surf, score_rect)
    return current_time


def obstacle_movement(obstacle_list):
    """Move and draw all obstacles."""
    if obstacle_list:
        for obstacle_rect in obstacle_list:
            obstacle_rect.x -= 5
            if obstacle_rect.bottom == 320:
                window_screen.blit(enemy, obstacle_rect)
            else:
                window_screen.blit(enemy2, obstacle_rect)
        obstacle_list = [ob for ob in obstacle_list if ob.x > -100]
        return obstacle_list
    else:
        return []


def collisions(player_rect, obstacles):
    global high_score
    """Check for collisions between player and obstacles."""
    for obstacle_rect in obstacles:
        if player_rect.colliderect(obstacle_rect):
            game_over_sound.play()
            if score > high_score:
                high_score = score 
            return False
    return True


def spawn_enemy(event):
    """Spawn and animate enemies based on timers."""
    global enemy_frame_index, enemy2_frame_index, enemy, enemy2

    if event.type == OBSTACLE_TIMER:
        if randint(0, 2):
            obstacle_rect_list.append(enemy.get_rect(bottomright=(randint(900, 1100), 320)))
        else:
            obstacle_rect_list.append(enemy2.get_rect(bottomright=(randint(900, 1100), 210)))

    if event.type == enemy_animation_timer:
        enemy_frame_index = (enemy_frame_index + 1) % len(enemy_frames)
        enemy = enemy_frames[enemy_frame_index]

    if event.type == enemy2_animation_timer:
        enemy2_frame_index = (enemy2_frame_index + 1) % len(enemy2_frames)
        enemy2 = enemy2_frames[enemy2_frame_index]


def player_animation():
    """Switch between walking and jumping sprites."""
    global player, player_index
    if player_rect.bottom < 320:
        player = player_jump
    else:
        player_index += 0.1
        if player_index >= len(player_walk):
            player_index = 0
        player = player_walk[int(player_index)]


def active_game():
    """Main game loop while active."""
    global final_score, player_gravity, obstacle_rect_list, game_active

    window_screen.blit(skybox, (0, 0))
    window_screen.blit(ground, (0, 320))

    final_score = display_score()

    # Gravity and player movement
    player_gravity += 1
    player_rect.y += player_gravity
    if player_rect.bottom >= 320:
        player_rect.bottom = 320

    player_animation()
    window_screen.blit(player, player_rect)

    # Obstacle movement
    obstacle_rect_list[:] = obstacle_movement(obstacle_rect_list)

    # Collision detection
    game_active = collisions(player_rect, obstacle_rect_list)


def inactive_game():
    global score, high_score
    window_screen.fill((64, 64, 64))
    window_screen.blit(player_walk[0], (frame_size_x // 2 - 30, frame_size_y // 2 - 30))

    game_name = font.render("Runner Game", False, "white")
    game_name = pygame.transform.scale2x(game_name)
    game_name_rect = game_name.get_rect(center=(400, 80))
    window_screen.blit(game_name, game_name_rect)

    if final_score > 0:
        score_message = font.render(f"Your Score: {final_score}", False, "white")
        score_message_rect = score_message.get_rect(center=(400, 350))
        high_score_message = font.render("Your high score :{}". format(high_score), False, "white")
        high_score_message_rect = high_score_message.get_rect(center = (400, 350))
        window_screen.blit(score_message, score_message_rect)
        window_screen.blit(high_score_message, high_score_message_rect)
    else:
        game_message = font.render("Press Space to start", False, "white")
        game_message_rect = game_message.get_rect(center=(400, 300))
        window_screen.blit(game_message, game_message_rect)


# ---------------- MAIN GAME LOOP ----------------
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            pygame.quit()
            exit()

        if game_active:
            spawn_enemy(event)
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE and player_rect.bottom == 320:
                player_gravity = -20
                jump_sound.play()
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_active = True
                start_time = int(pygame.time.get_ticks() / 1000)
                obstacle_rect_list.clear()
                player_rect.bottom = 320
                player_gravity = 0

    if game_active:
        active_game()
    else:
        inactive_game()

    pygame.display.update()
    clock.tick(FPS)
