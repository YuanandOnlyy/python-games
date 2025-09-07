import pygame
import random
pygame.init()
#screen
height=500
width=400
screen=pygame.display.set_mode([width,height])
pygame.display.set_caption("Bai jump")
#colors
white = (255, 255, 255)
black = (0,0,0)
gray = (56,56,56)
bg=white
score=0
#doodler position
player_x=170
player_y=420

#yung tatalunan
platforms = [
    [175, 480, 70, 10],
    [85, 370, 70, 10],
    [265, 370, 70, 10],
    [175, 260, 70, 10],  # Adjusted y-coordinate from 480 to 260
    [85, 150, 70, 10],
    [265, 150, 70, 10],
    [175, 40, 70, 10]
]
talunans=[]
jump=False
y_change=0
#para gumalaw
x_change=0
doodler_speed=3
#doodler image
doodler=pygame.transform.scale(pygame.image.load("doodles.png"),(70,70))
#fps
fps=60
#font
font=pygame.font.Font("freesansbold.ttf",16)
#time
timer=pygame.time.Clock()

#check collisions
def check_collisions(rect_list, j):
    global player_x, player_y, y_change

    doodler_rect = pygame.Rect(player_x+20, player_y + 60, 10, 5)

    for rect in rect_list:
        if rect.colliderect(doodler_rect) and not jump and y_change > 0:
            j = True

    return j


#update the doodler y position everyloop
def update_doodler(y_pos):
    global jump
    global y_change
    talon = 10
    gravity=.4

    if jump:
        y_change= -talon
        jump=False
    y_pos += y_change
    y_change += gravity   
    return y_pos

#para gumalaw yung platforms saka mawala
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

    for i in range(len(platforms)):
        talunan=pygame.draw.rect(screen,black,platforms[i],0,3)
        talunans.append(talunan)

    for event in pygame.event.get():

        if event.type==pygame.QUIT:
            running=False

        if event.type==pygame.KEYDOWN:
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
    player_x += x_change
    player_y=update_doodler(player_y)
    platforms=update_platforms(platforms,player_y,y_change)


    pygame.display.flip()
pygame.quit()
