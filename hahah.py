import pygame
import random
from pygame.locals import *

pygame.init()
#screen
height=500
width=400
screen=pygame.display.set_mode([width,height])
pygame.display.set_caption("Bai jump")
#library of contents
white = (255, 255, 255)
black = (0,0,0)
gray = (56,56,56)
red=  (200, 0, 0)
bg=white
doodler=pygame.transform.scale(pygame.image.load("doodles.png"),(50,70))    #doodler image
fps=60  #fps
font=pygame.font.Font("freesansbold.ttf",16)    #font
timer=pygame.time.Clock()   #time

#game variables
player_x=170        #doodler position
player_y=400
platforms = [
    [175, 480, 70, 10],
    [85, 370, 70, 10],
    [265, 370, 70, 10],
    [175, 260, 70, 10],  # Adjusted y-coordinate from 480 to 260
    [85, 150, 70, 10],
    [265, 150, 70, 10],
    [175, 40, 70, 10]
]

y_change=0
x_change=0
jump=False
doodler_speed=3
score=0
high_score=0
score_last=0
game_over=False
#update the doodler y position everyloop
def update_doodler(y_pos):
    global jump
    global y_change
    talon = 9
    gravity=.3


    if jump:
        y_change= -talon
        jump=False
    y_pos += y_change
    y_change += gravity   
    return y_pos

#check collisions
def check_collisions(rect_list, j):
  def check_collisions(rect_list, j):
    global player_x 
    global player_y
    global y_change

    for i in range(len(rect_list)):
        # Check for collision when doodler is moving downward or when it's on the platform
        if rect_list[i].colliderect([player_x + 20, player_y + 60, 25, 5]) and (y_change > 0 or player_y + 70 == rect_list[i].y):
            j = True
    return j

#platform update

def update_platforms(bai_list, y_pos, change):
    global   score
    if y_pos < 450 and change < 0:
        for i in range(len(bai_list)):
            bai_list[i][1] -= change

        for item in range(len(bai_list)):
            if bai_list[item][1] > 500:
                # Update the existing platform instead of reassigning bai_list
                bai_list[item] = [random.randint(10, 320), random.randint(-50, -30), 70, 10]
                score += 1
    return bai_list

running=True
while running:

    timer.tick(fps)
    screen.fill(bg)
    screen.blit(doodler, (player_x,player_y))
    talunans=[]
    score_text=font.render("Score: "+str(score),True,black,bg)
    screen.blit(score_text,  (290,10))
    high_score_text=font.render("High Score: "+str(high_score),True,black,bg)
    screen.blit(high_score_text,  (280,40))

    for i in range(len(platforms)):
        talunan=pygame.draw.rect(screen,black,platforms[i],0,3)
        talunans.append(talunan)

    for event in pygame.event.get():

        if event.type==pygame.QUIT:
            running=False

        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_SPACE:
                game_over=False
                score=0
                player_x=190
                player_y=400
                background=white
                score_last=0
                platforms=platforms = [
                                        [175, 480, 70, 10],
                                        [85, 370, 70, 10],
                                        [265, 370, 70, 10],
                                        [175, 260, 70, 10],  
                                        [85, 150, 70, 10],
                                        [265, 150, 70, 10],
                                        [175, 40, 70, 10]
                                    ]

            if event.key==pygame.K_LEFT:
                x_change=-doodler_speed
            if event.key==pygame.K_RIGHT:
                x_change=doodler_speed
        if event.type==pygame.KEYUP:
            if event.key==pygame.K_LEFT:
                x_change=0
            if event.key==pygame.K_RIGHT:
                x_change=0
    
    jump = check_collisions(talunans,jump)
    if player_y <450:
        player_y=update_doodler(player_y)
    else:
        game_over=True
        y_change=0
        x_change=0

    player_x += x_change
    player_y=update_doodler(player_y)
    platforms=update_platforms(platforms,player_y,y_change)

    if player_x < -20:
        player_x=-20
    elif player_x > 330:
        player_x=330


    if x_change > 0:
       doodler=pygame.transform.scale(pygame.image.load("doodles.png"),(50,70)) 
    elif  x_change <0:
        doodler=pygame.transform.flip(pygame.transform.scale(pygame.image.load("doodles.png"),(50,70)),1,0)
    if score > high_score:
        high_score=score

    if score - score_last > 5:
        score_last=score
        bg=(random.randint(1,255),random.randint(1,255),random.randint(1,255))

    if game_over:
        pygame.draw.rect(screen, black, (0, 80, width, 100))
        font = pygame.font.SysFont(None, 30, bold=True)
        text = font.render('GAME OVER', True, red)
        text_rect = text.get_rect()
        text_rect.center = (width / 2, 100)
        screen.blit(text, text_rect)

        font = pygame.font.SysFont(None, 30, bold=True)
        text1 = font.render("DO YOU WANT TO PLAY AGAIN? Yes(Y) / No(N)", True, white)
        text_rect1 = text1.get_rect()
        text_rect1.center = (width / 2, 150)  # Adjust the vertical position as needed
        screen.blit(text1, text_rect1)

        while game_over:  # This while loop was not indented correctly in your original code

            timer.tick(fps)

            for event in pygame.event.get():
                if event.type == QUIT:
                    game_over = False

                if event.type == KEYDOWN:

                    if event.key == K_y:
                        # Reset the game
                        game_over = False
                        speed = 2
                        score = 0

                    elif event.key == K_n:
                        # Exit the loops
                        game_over = False
                        running = False

            pygame.display.flip()

pygame.quit()