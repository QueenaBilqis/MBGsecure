import pygame
from pygame.locals import *
import sys

# Inisialisasi pygame
pygame.init()

# Ukuran layar
frame_size_x = 900
frame_size_y = 500

# Konstanta permainan
FPS = 60
velocity = 5
green_hit = pygame.USEREVENT + 1
blue_hit = pygame.USEREVENT + 2
ship_width = 55
ship_height = 40
max_num_of_bullet = 5
bullet_velocity = 7

# Layar game
window_screen = pygame.display.set_mode((frame_size_x, frame_size_y))
pygame.display.set_caption("Space Shooter")

# Warna
white = (255, 255, 255)
black = (0, 0, 0)
green = (110, 194, 54)
blue = (23, 54, 235)

# Font dan border
health_font = pygame.font.SysFont('Impact', 40)
winner_font = pygame.font.SysFont('Impact', 100)
border = pygame.Rect((frame_size_x // 2) - 5, 0, 10, frame_size_y)

# Gambar & suara
background = pygame.transform.scale(pygame.image.load('SpaceShooter/gallery/sprites/background.png'), (frame_size_x, frame_size_y)).convert()
space_shooter_logo = pygame.image.load('SpaceShooter/gallery/sprites/space_shooter.png').convert_alpha()
space_shooter_logo = pygame.transform.scale(space_shooter_logo, (300, 150))

green_ship_img = pygame.transform.rotate(pygame.image.load('SpaceShooter/gallery/sprites/shipGreen.png'), 270)
blue_ship_img = pygame.transform.rotate(pygame.image.load('SpaceShooter/gallery/sprites/shipBlue.png'), 90)
green_ship = pygame.transform.scale(green_ship_img, (ship_width, ship_height)).convert_alpha()
blue_ship = pygame.transform.scale(blue_ship_img, (ship_width, ship_height)).convert_alpha()

bullet_fire_sound = pygame.mixer.Sound('SpaceShooter/gallery/audio/sfx_fire.ogg')
bullet_hit_sound = pygame.mixer.Sound('SpaceShooter/gallery/audio/sfx_hit.ogg')
game_end_sound = pygame.mixer.Sound('SpaceShooter/gallery/audio/sfx_game_over.ogg')

# Fungsi menangani peluru
def handle_bullets(green_bullets, blue_bullets, green, blue):
    for bullet in green_bullets[:]:
        bullet.x += bullet_velocity
        if blue.colliderect(bullet):
            pygame.event.post(pygame.event.Event(blue_hit))
            green_bullets.remove(bullet)
        elif bullet.x > frame_size_x:
            green_bullets.remove(bullet)

    for bullet in blue_bullets[:]:
        bullet.x -= bullet_velocity
        if green.colliderect(bullet):
            pygame.event.post(pygame.event.Event(green_hit))
            blue_bullets.remove(bullet)
        elif bullet.x < 0:
            blue_bullets.remove(bullet)

# Gerakan pemain
def blue_movement_handler(keys_pressed, blue):
    if keys_pressed[pygame.K_LEFT] and blue.x - velocity > border.x + border.width - 5:
        blue.x -= velocity
    if keys_pressed[pygame.K_RIGHT] and blue.x + velocity + blue.width < frame_size_x - 5:
        blue.x += velocity
    if keys_pressed[pygame.K_UP] and blue.y - velocity > 0:
        blue.y -= velocity
    if keys_pressed[pygame.K_DOWN] and blue.y + velocity + blue.height < frame_size_y - 5:
        blue.y += velocity

def green_movement_handler(keys_pressed, green):
    if keys_pressed[pygame.K_w] and green.y - velocity > 0:
        green.y -= velocity
    if keys_pressed[pygame.K_a] and green.x - velocity > -5:
        green.x -= velocity
    if keys_pressed[pygame.K_s] and green.y + velocity + green.height < frame_size_y - 5:
        green.y += velocity
    if keys_pressed[pygame.K_d] and green.x + velocity + green.width < border.x - 5:
        green.x += velocity

# Fungsi menggambar ulang layar
def draw_window(green_rect, blue_rect, green_bullets, blue_bullets, green_health, blue_health):
    window_screen.blit(background, (0, 0))
    pygame.draw.rect(window_screen, black, border)

    green_health_text = health_font.render("Health: " + str(green_health), 1, white)
    blue_health_text = health_font.render("Health: " + str(blue_health), 1, white)

    window_screen.blit(green_health_text, (10, 10))
    window_screen.blit(blue_health_text, (frame_size_x - blue_health_text.get_width() - 10, 10))

    window_screen.blit(green_ship, (green_rect.x, green_rect.y))
    window_screen.blit(blue_ship, (blue_rect.x, blue_rect.y))

    for bullet in green_bullets:
        pygame.draw.rect(window_screen, green, bullet)
    for bullet in blue_bullets:
        pygame.draw.rect(window_screen, blue, bullet)

    pygame.display.update()

# Fungsi menampilkan pemenang
def draw_winner(text):
    winner_text = winner_font.render(text, 1, white)
    window_screen.blit(winner_text, (frame_size_x // 2 - winner_text.get_width() // 2, frame_size_y // 2 - winner_text.get_height() // 2))
    pygame.display.update()
    game_end_sound.play()
    pygame.time.delay(5000)

# Fungsi utama game
def main():
    clock = pygame.time.Clock()

    green_rect = pygame.Rect(100, 100, ship_width, ship_height)
    blue_rect = pygame.Rect(700, 300, ship_width, ship_height)

    green_bullets = []
    blue_bullets = []
    green_health = 10
    blue_health = 10

    running = True
    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                pygame.quit()
                sys.exit()

            # Tembak peluru
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_z and len(green_bullets) < max_num_of_bullet:
                    bullet = pygame.Rect(green_rect.x + green_rect.width, green_rect.y + green_rect.height // 2, 10, 5)
                    green_bullets.append(bullet)
                    bullet_fire_sound.play()

                if event.key == pygame.K_m and len(blue_bullets) < max_num_of_bullet:
                    bullet = pygame.Rect(blue_rect.x, blue_rect.y + blue_rect.height // 2, 10, 5)
                    blue_bullets.append(bullet)
                    bullet_fire_sound.play()

            # Hit detection
            if event.type == green_hit:
                green_health -= 1
                bullet_hit_sound.play()

            if event.type == blue_hit:
                blue_health -= 1
                bullet_hit_sound.play()

        # Cek pemenang
        winner_text = ""
        if green_health <= 0:
            winner_text = "Blue Wins!"
        elif blue_health <= 0:
            winner_text = "Green Wins!"

        if winner_text != "":
            draw_winner(winner_text)
            break

        keys_pressed = pygame.key.get_pressed()
        green_movement_handler(keys_pressed, green_rect)
        blue_movement_handler(keys_pressed, blue_rect)

        handle_bullets(green_bullets, blue_bullets, green_rect, blue_rect)

        draw_window(green_rect, blue_rect, green_bullets, blue_bullets, green_health, blue_health)

    welcome_screen()

# Layar awal / Welcome screen
def welcome_screen():
    while True:
        window_screen.blit(background, (0, 0))
        window_screen.blit(space_shooter_logo, (frame_size_x // 3, 40))
        welcome_font = pygame.font.SysFont("Impact", 24)
        welcome_text = welcome_font.render("Press Any Key To Begin...", 1, white)
        window_screen.blit(welcome_text, (frame_size_x // 2 - welcome_text.get_width() // 2, frame_size_y // 2))

        for event in pygame.event.get():
            if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                main()
        pygame.display.update()

# Mulai dari welcome screen
welcome_screen()
