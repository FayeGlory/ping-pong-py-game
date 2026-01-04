import pygame, sys, random

def player_movement():
    player_rect.y += player_speed

    if player_rect.top <= table.top:
        player_rect.top = table.top
    if player_rect.bottom >= table.bottom:
        player_rect.bottom = table.bottom

def ball_movement():
    global ball_speed_x, ball_speed_y, computer_score, player_score
    ball_rect.x += ball_speed_x
    ball_rect.y += ball_speed_y

    if ball_rect.left <= table.left:
        computer_score += 1
        ball_restart()
    if ball_rect.right >= table.right:
        player_score += 1
        ball_restart()

    if ball_rect.bottom >= table.bottom or ball_rect.top <= table.top:
        pong_hit = pygame.mixer.Sound("pong_hit.mp3")
        pong_hit.play()
        ball_speed_y *= -1
    
    if ball_rect.colliderect(player_rect) or ball_rect.colliderect(computer_rect):
        pong_hit = pygame.mixer.Sound("pong_hit.mp3")
        pong_hit.play()
        ball_speed_x *= -1
    
def ball_restart():
    global ball_speed_x, ball_speed_y
    ball_rect.center = table.center
    ball_speed_y *= random.choice((1, -1))
    ball_speed_x *= random.choice((1, -1))

def computer_movement():
    if computer_rect.top < ball_rect.y:
        computer_rect.top += computer_speed
    if computer_rect.bottom > ball_rect.y:
        computer_rect.bottom -= computer_speed


    if computer_rect.top <= table.top:
        computer_rect.top = table.top
    if computer_rect.bottom >= table.bottom:
        computer_rect.bottom = table.bottom

def show_score():
    p_score = font.render("Player Score: " + str(player_score), True, (255, 255, 255))
    c_score = font.render("Computer Score: " + str(computer_score), True, (255, 255, 255))
    screen.blit(p_score, (20, 0))
    screen.blit(c_score, (900, 0))

pygame.init()
clock = pygame.time.Clock()


# Screen
screen_width = 1280
screen_height = 800
screen = pygame.display.set_mode((screen_width, screen_height))

# Background
background = pygame.image.load("pingpongtable.png")
background = pygame.transform.scale(background, (screen_width, screen_height))

# Icon and caption
icon = pygame.image.load("pingpongicon.png")
pygame.display.set_icon(icon)
pygame.display.set_caption("Ping Pong")

# Table
table = pygame.Rect(100, 65, 1082, 670)

# Player
playerImg = pygame.image.load("PingPongRed.png")
player_rect = playerImg.get_rect()
player_rect.midleft = (table.left - 30, table.centery)
player_speed = 0

# Computer
computerImg = pygame.image.load("PingPongRed.png")
computer_rect = computerImg.get_rect()
computer_rect.midright = (table.right + 30, table.centery)
computer_speed = 8

# Ball
ballImg = pygame.image.load("ball.png")
ball_rect = ballImg.get_rect(center=table.center)
ball_speed_x = 9
ball_speed_y = 9

# Score
player_score = 0
computer_score = 0
font = pygame.font.Font("freesansbold.ttf", 28)
    

white = (255, 255, 255)

# Game loop
while True:
    # Background Image
    screen.blit(background, (0, 0))

    # Ending the game
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                player_speed = 8
            if event.key == pygame.K_UP:
                player_speed = -8

        if event.type == pygame.KEYUP:
            player_speed = 0

    # Animations
    player_movement()
    ball_movement()
    computer_movement()

    # Visuals
    pygame.draw.rect(screen, white, table, width=1)
    screen.blit(playerImg, player_rect)
    screen.blit(computerImg, computer_rect)
    screen.blit(ballImg, ball_rect)
    show_score()

    pygame.display.flip()
    clock.tick(60)