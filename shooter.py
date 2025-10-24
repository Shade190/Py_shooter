import pygame
from random import randint

pygame.init()
frame_size_x = 800
frame_size_y = 400
window_screen = pygame.display.set_mode((frame_size_x, frame_size_y))
pygame.display.set_caption("Shooter Game")
clock = pygame.time.Clock()
FPS = 60
font = pygame.font.Font("Story_script/Shooter.ttf", 32)
start_time = 0
game_active = False
target = pygame.image.load("sprites/target/Screenshot 2025-08-22 170231.png").convert_alpha()
target = pygame.transform.scale(target, (60, 60))
shoot = pygame.image.load("sprites/image/tembakan.png").convert_alpha()
ground = pygame.image.load("sprites/tanah.png").convert()
sky = pygame.image.load("sprites/gurun.png").convert()
sky = pygame.transform.scale2x(sky)
score = 0
high_score = 0
lives = 3
target_x = [100, 340, 580]
target_y = [50, 230, 150]
target_speed = 5
shooting = False
shoot_time = 0
shoot_duration = 200  
death_time = 0
death_duration = 100  
game_over = False
game_over_sound = pygame.mixer.Sound("audio/death.mp3")
tembakan_peluru = pygame.mixer.Sound("audio/tembakan_peluru.mp3")
shooter_game = font.render("Shooter Game", False, (200, 100, 50))
shooter_game = pygame.transform.scale2x(shooter_game)
shooter_game_rect = shooter_game.get_rect(center = (400, 80))

def sisa_peluru():
    peluru = 6
    for i in range(peluru):
        window_screen.blit(shoot, (750-(i*30), 50))


def display_score():
    current_time = int(pygame.time.get_ticks() / 600) - start_time
    score = font.render(f"{current_time}", False, "white")
    score_rect = score.get_rect(center = (400, 50))
    window_screen.blit(score, score_rect)
    return current_time

def inactive_game():
    global score, high_score
    window_screen.blit(sky, (0, 0))
    window_screen.blit(ground, (0, 320))
    overlay = pygame.Surface((frame_size_x, frame_size_y), pygame.SRCALPHA)
    overlay.fill((64,64,64, 180))
    window_screen.blit(overlay, (0,0))
    game_name = font.render("Shooter", False, "white")
    game_name = pygame.transform.scale2x(game_name)
    game_name_rect = game_name.get_rect(center = (400, 80))
    game_message = font.render("Press Space to start", False, "white")
    game_message_rect = game_message.get_rect(center = (400, 300))
    score_massage = font.render("Your score : {}".format(score), False, "white")
    score_massage_rect = score_massage.get_rect(center = (400, 320))
    high_score_massage = font.render("Your high score : {}".format(high_score), False, "white")
    high_score_massage_rect = high_score_massage.get_rect(center = (400, 350))
    window_screen.blit(game_name, game_name_rect)
    if score == 0:
        window_screen.blit(game_message, game_message_rect)
    else:
        window_screen.blit(score_massage, score_massage_rect)
        window_screen.blit(high_score_massage, high_score_massage_rect)

def active_game():
    global score, lives
    window_screen.blit(ground, (0, 320))
    window_screen.blit(sky, (0, 0))
    window_screen.blit(target, (target_x[0], target_y[0]))
    window_screen.blit(target, (target_x[1], target_y[1]))
    window_screen.blit(target, (target_x[2], target_y[2]))

    if score == 5:
        winning_screen()
    if lives == 0:
        losing_screen()
    # score = display_score()

def spawn_target():
    global target_x, target_y
    for i in range(3):
        if target_x[i] < -60:
            target_x[i] = 800
            target_y[i] = randint(50, 250)
            
def lose_condition():
    global lives, death_time, game_over, game_active
    if not game_over:
        for i in range(3):
            if target_x[i] < 0:
                lives -= 1
                target_x[i] = 800
                target_y[i] = randint(50, 250)
                if lives <= 0:
                    game_over = True
                    death_time = pygame.time.get_ticks()
                    game_active = False
    else:
        current_time = pygame.time.get_ticks()
        if current_time - death_time >= death_duration:
            game_over = False

def winning_screen():
    global score, high_score
    window_screen.blit(sky, (0, 0))
    window_screen.blit(ground, (0, 320))
    overlay = pygame.Surface((frame_size_x, frame_size_y), pygame.SRCALPHA)
    overlay.fill((64,64,64, 180))
    window_screen.blit(overlay, (0,0))
    win_message = font.render("You Win!", False, "white")
    win_message_rect = win_message.get_rect(center = (400, 200))
    score_massage = font.render("Your score : {}".format(score), False, "white")
    score_massage_rect = score_massage.get_rect(center = (400, 240))
    high_score_massage = font.render("Your high score : {}".format(high_score), False, "white")
    high_score_massage_rect = high_score_massage.get_rect(center = (400, 280))
    window_screen.blit(win_message, win_message_rect)
    window_screen.blit(score_massage, score_massage_rect)
    window_screen.blit(high_score_massage, high_score_massage_rect)

def losing_screen():
    global score, high_score
    window_screen.blit(sky, (0, 0))
    window_screen.blit(ground, (0, 320))
    overlay = pygame.Surface((frame_size_x, frame_size_y), pygame.SRCALPHA)
    overlay.fill((64,64,64, 180))
    window_screen.blit(overlay, (0,0))
    lose_message = font.render("You Lose!", False, "white")
    lose_message_rect = lose_message.get_rect(center = (400, 200))
    score_massage = font.render("Your score : {}".format(score), False, "white")
    score_massage_rect = score_massage.get_rect(center = (400, 240))
    high_score_massage = font.render("Your high score : {}".format(high_score), False, "white")
    high_score_massage_rect = high_score_massage.get_rect(center = (400, 280))
    window_screen.blit(lose_message, lose_message_rect)
    window_screen.blit(score_massage, score_massage_rect)
    window_screen.blit(high_score_massage, high_score_massage_rect)

def moving_target():
    global target_x
    for i in range(3):
        target_x[i] -= target_speed
        if target_x[i] < -60:
            target_x[i] = 800
            target_y[i] = randint(50, 250)

def life_display():
    global lives
    life_text = font.render(f"Lives: {lives}", False, "white")
    life_rect = life_text.get_rect(topleft = (10, 10))
    window_screen.blit(life_text, life_rect)
    score_text = font.render(f"score: {score}", False, "white")
    score_rect = score_text.get_rect(topleft = (10, 60))
    window_screen.blit(score_text, score_rect)



while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT or (event.type ==
        pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_active = True
        if event.type == pygame.MOUSEBUTTONDOWN:
            tembakan_peluru.play()
            hit = False
            for i in range(3):
                target_rect = target.get_rect(topleft=(target_x[i], target_y[i]))
                if target_rect.collidepoint(event.pos):
                    score += 1
                    hit = True
            if not hit:
                lives -= 1
        
    if game_active:
        active_game()
        moving_target()
        spawn_target()
        life_display()
    else:
        inactive_game()
        lose_condition()



    pygame.display.update()
    clock.tick(FPS)