import pygame
from pygame.locals import *
import button
import random
import time
import pygame as p
import pygame.mixer

pygame.init()

# Create the window
width, height = 500, 500
screen_size = (width, height)
screen = pygame.display.set_mode(screen_size)
pygame.display.set_caption('Bai Game')

# Load button images
game1_image = pygame.image.load("racing.png").convert_alpha()
game2_image = pygame.image.load("doodlejump.png").convert_alpha()
game3_image = pygame.image.load("animal.png").convert_alpha()

new_size = (350, 300)  

# Resize images
game1_image = pygame.transform.scale(game1_image, new_size)
game2_image = pygame.transform.scale(game2_image, new_size)
game3_image = pygame.transform.scale(game3_image, new_size)

# Create button instances
game1 = button.Button(120, 50, game1_image, 0.7)
game2 = button.Button(120, 170, game2_image, 0.7)
game3 = button.Button(120, 300, game3_image, 0.7)

run = True
while run:
    screen.fill((180,238,180))
    font = pygame.font.SysFont("Classic", 80, bold=True)
    select_text = font.render('SELECT GAME', True, (248,248,255))
    outline_text = font.render('SELECT GAME', True, (0, 0, 0))
    select_rect = select_text.get_rect()
    select_rect.center = (width // 2, 50)
    screen.blit(select_text, select_rect)

    outline_rect = select_rect.copy()
    outline_rect.x -= 2  
    outline_rect.y -= 7

    screen.blit(outline_text, outline_rect)
    screen.blit(select_text, select_rect)
    # Draw buttons and check for button press
    if game1.draw(screen):
        print("Start Game 1")
        gray = (56,56,56)
        green = (0,139,69)
        red = (200, 0, 0)
        white = (255, 255, 255)
        black = (0,0,0)

        # Road and marker sizes
        road_width = 300
        marker_width = 10
        marker_height = 50

        # coordinates nung linya
        left_lane, center_lane, right_lane = 150, 250, 350
        lanes = [left_lane, center_lane, right_lane]

        # Road and edge markers
        road = (100, 0, road_width, height)
        left_edge_marker = (95, 0, marker_width, height)
        right_edge_marker = (395, 0, marker_width, height)

        # para nagalaw yung linya
        lane_marker_move_y = 0

        # coordinate nung kotse kung san ang pwesto
        player_x, player_y = 250, 400

        # bilis nung takbo framerate
        clock = pygame.time.Clock()
        fps = 120

        # Game settings
        gameover = False
        speed = 2
        score = 0

        class Vehicle(pygame.sprite.Sprite): #(ang sprite ay para sa mga 2D objects)
            def __init__(self, image, x, y):
                super().__init__()
                image_scale = 45 / image.get_rect().width
                new_width = int(image.get_rect().width * image_scale)
                new_height = int(image.get_rect().height * image_scale)
                self.image = pygame.transform.scale(image, (new_width, new_height))
                self.rect = self.image.get_rect()
                self.rect.center = [x, y]

        #dito ay yung sa kotse na pula yung gamit ng player
        class PlayerVehicle(Vehicle):
            def __init__(self, x, y):
                image = pygame.image.load('images/car.png')
                super().__init__(image, x, y)

        # Sprite groups gamit ito para ma group yung multiple sprites
        player_group = pygame.sprite.Group()
        vehicle_group = pygame.sprite.Group()

        # Create the player's car
        player = PlayerVehicle(player_x, player_y)
        player_group.add(player)

        # Load the vehicle images
        image_filenames = ['pickup_truck.png', 'semi_trailer.png', 'taxi.png', 'van.png']
        vehicle_images = [pygame.image.load('images/' + filename) for filename in image_filenames]

        # Load the crash image
        crash = pygame.image.load('images/crash.png')
        crash_rect = crash.get_rect()

        # Sounds
        game_over_sound = pygame.mixer.Sound('nabangga.wav')
        pygame.mixer.music.load('driving].mp3')
        pygame.mixer.music.play(-1)

        # Game loop
        running = True
        while running:
            clock.tick(fps)
            
            for event in pygame.event.get():
                if event.type == QUIT:
                    running = False
                elif event.type == KEYDOWN:
                    if event.key == K_LEFT and player.rect.center[0] > left_lane:
                        player.rect.x -= 100
                    elif event.key == K_RIGHT and player.rect.center[0] < right_lane:
                        player.rect.x += 100

                        # Check for side swipe collision after changing lanes
                        for vehicle in vehicle_group:
                            if pygame.sprite.collide_rect(player, vehicle):
                                gameover = True

                                # Place the player's car next to the other vehicle
                                if event.key == K_LEFT:
                                    player.rect.left = vehicle.rect.right
                                    crash_rect.center = [player.rect.left, (player.rect.center[1] + vehicle.rect.center[1]) / 2]
                                elif event.key == K_RIGHT:
                                    player.rect.right = vehicle.rect.left
                                    crash_rect.center = [player.rect.right, (player.rect.center[1] + vehicle.rect.center[1]) / 2]

            # Draw the grass
            screen.fill(green)

            # Draw the road
            pygame.draw.rect(screen, gray, road)

            # Draw the edge markers
            pygame.draw.rect(screen, white, left_edge_marker)
            pygame.draw.rect(screen, white, right_edge_marker)

            # Draw the lane markers
            lane_marker_move_y += speed * 2
            if lane_marker_move_y >= marker_height * 2:
                lane_marker_move_y = 0
            for y in range(marker_height * -2, height, marker_height * 2):
                pygame.draw.rect(screen, white, (left_lane + 45, y + lane_marker_move_y, marker_width, marker_height))
                pygame.draw.rect(screen, white, (center_lane + 45, y + lane_marker_move_y, marker_width, marker_height))

            # Draw the player's car
            player_group.draw(screen)

            # Add a vehicle
            if len(vehicle_group) < 2:
                add_vehicle = True
                for vehicle in vehicle_group:
                    if vehicle.rect.top < vehicle.rect.height * 1.5:
                        add_vehicle = False

                if add_vehicle:
                    lane = random.choice(lanes)
                    image = random.choice(vehicle_images)
                    vehicle = Vehicle(image, lane, height / -2)
                    vehicle_group.add(vehicle)

            # Move the vehicles
            for vehicle in vehicle_group:
                vehicle.rect.y += speed

                # Remove vehicle once it goes off screen
                if vehicle.rect.top >= height:
                    vehicle.kill()
                    score += 1

                    # Speed up the game after passing 5 vehicles
                    if score > 0 and score % 5 == 0:
                        speed += 1

            # Draw the vehicles
            vehicle_group.draw(screen)

            # Display the score
            font = pygame.font.SysFont(None,30,bold=True)
            text = font.render('Score: ' + str(score), True, white)
            text_rect = text.get_rect()
            text_rect.center = (50, 30)
            screen.blit(text, text_rect)
        

            # Check for a head-on collision
            if pygame.sprite.spritecollide(player, vehicle_group, True):
                gameover = True
                crash_rect.center = [player.rect.center[0], player.rect.top]

            # Display game over
            if gameover:
                pygame.mixer.music.stop()  # Stop background music
                game_over_sound.play()  # Play crash sound
                screen.blit(crash, crash_rect)
                pygame.draw.rect(screen, black, (0, 80, width, 100))
                font = pygame.font.SysFont(None,30,bold=True)
                text = font.render('GAME OVER', True, red)
                text_rect = text.get_rect()
                text_rect.center = (width / 2, 100)
                screen.blit(text, text_rect)
                
                font = pygame.font.SysFont(None,30,bold=True)
                text1 = font.render("DO YOU WANT TO PLAY AGAIN? Yes(Y) / No(N)", True, white)
                text_rect1 = text1.get_rect()
                text_rect1.center = (width / 2, 150)  # Adjust the vertical position as needed
                screen.blit(text1, text_rect1)

            pygame.display.update()
        
            # Play again or exit ito
            while gameover:
                clock.tick(fps)
            
                for event in pygame.event.get():
                    if event.type == QUIT:
                        gameover = False

                    if event.type == KEYDOWN:
                        if event.key == K_y:
                            # Reset the game
                            gameover = False
                            speed = 2
                            score = 0
                            vehicle_group.empty()
                            player.rect.center = [player_x, player_y]
                            pygame.mixer.music.play(-1)  # Restart background music
                        elif event.key == K_n:
                        
                            # Exit the loops
                            gameover = False
                            running = False


    if game2.draw(screen):
        print("Start Game 2")
        #library of contents
        white = (255, 255, 255)
        black = (0,0,0)
        gray = (56,56,56)
        bg=white
        doodler=pygame.transform.scale(pygame.image.load("doodles.png"),(50,70))    #doodler image
        fps=60  #fps
        font=pygame.font.Font("freesansbold.ttf",16)    #font
        timer=pygame.time.Clock()   #time
        pygame.mixer.init()
        jump_sound = pygame.mixer.Sound("talonka.mp3") 

        #game variables
        player_x=170        #doodler position
        player_y=400
        platforms = [
            [175, 480, 70, 10],
            [85, 370, 70, 10],
            [265, 370, 70, 10],
            [175, 260, 70, 10],  
            [85, 150, 70, 10],
            [265, 150, 70, 10],
            [175, 40, 70, 10]
        ]

        y_change=0
        x_change=0
        jump=False
        doodler_speed=4
        score=0
        high_score=0
        score_last=0

        #update the doodler y position everyloop
        def update_doodler(y_pos):
            global jump
            global y_change
            talon = 9
            gravity=.3


            if jump:
                y_change= -talon
                jump=False
                jump_sound.play() 
            y_pos += y_change
            y_change += gravity   
            return y_pos

        #check collisions
        def check_collisions(rect_list, j):
            global player_x 
            global player_y
            global y_change #direction of player

            for i in range(len(rect_list)):
                if rect_list[i].colliderect([player_x+20,player_y+60,25,5]) and jump==False and y_change > 0:
                    j=True
            return j

        #platform update

        def update_platforms(bai_list, y_pos, change):
            global score
            if y_pos < 450 and change < 0:
                for i in range(len(bai_list)):
                    bai_list[i][1] -= change

                for item in range(len(bai_list)):
                    if bai_list[item][1] > 500:
                        # Update the existing platform 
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
            screen.blit(score_text,  (400,10))
            high_score_text=font.render("High Score: "+str(high_score),True,black,bg)
            screen.blit(high_score_text,  (380,40))
            #draw platform
            for i in range(len(platforms)):
                talunan=pygame.draw.rect(screen,black,platforms[i],0,3)
                talunans.append(talunan)
            #controls
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_SPACE:
                        game_over = False
                        score = 0
                        player_x = 190
                        player_y = 400
                        background = white
                        score_last = 0
                        platforms = [
                            [175, 480, 70, 10],
                            [85, 370, 70, 10],
                            [265, 370, 70, 10],
                            [175, 260, 70, 10],
                            [85, 150, 70, 10],
                            [265, 150, 70, 10],
                            [175, 40, 70, 10]
                                ]
                    elif event.key == pygame.K_LEFT:
                        x_change = -doodler_speed
                    elif event.key == pygame.K_RIGHT:
                        x_change = doodler_speed
                elif event.type == pygame.KEYUP:
                    if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                        x_change = 0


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

            if score - score_last > 3:
                score_last=score
                bg=(random.randint(1,255),random.randint(1,255),random.randint(1,255))

            pygame.display.flip()
         
            
    if game3.draw(screen):
        print("Start Game 3")
        class Pusa(p.sprite.Sprite):
            def __init__(self):
                super().__init__()
                self.x = 50
                self.y = HEIGHT / 2
                self.vel = 8
                self.width = 100
                self.height = 50

                # IMAGES
                self.cat1 = p.image.load('cat1.png')
                self.cat2 = p.image.load('cat2.png')
                self.cat1 = p.transform.scale(self.cat1, (self.width, self.height))
                self.cat2 = p.transform.scale(self.cat2, (self.width, self.height))

                self.image = self.cat1
                self.rect = self.image.get_rect()
                self.mask = p.mask.from_surface(self.image)
                
                #MUSIC
                p.mixer.init()
                start_music = p.mixer.Sound('meow.mp3') 
                start_music.play()
                
               
    
                
            def update(self):
                self.movement()
                self.correction()
                self.checkCollision()
                self.rect.center = (self.x, self.y)

            # Pang-galaw
            def movement(self): 
                
                keys = p.key.get_pressed()
                if keys[p.K_LEFT]:
                    self.x -= self.vel
                    self.image = self.cat2
                    
                elif keys[p.K_RIGHT]:
                    self.x += self.vel
                    self.image = self.cat1
                    
                if keys[p.K_UP]:
                    self.y -= self.vel
                  
                elif keys[p.K_DOWN]:
                    self.y += self.vel
        

            def correction(self):
                if self.x - self.width / 2 < 0:
                    self.x = self.width / 2
                elif self.x + self.width / 2 > WIDTH:
                    self.x = WIDTH - self.width / 2
                if self.y - self.height / 2 < 0:
                    self.y = self.height / 2
                elif self.y + self.height / 2 > HEIGHT:
                    self.y = HEIGHT - self.height / 2

            def checkCollision(self):
                car_check = p.sprite.spritecollide(self, car_group, False, p.sprite.collide_mask)
                if car_check:
                    explosion.explode(self.x, self.y)
                    
            
        class Car(p.sprite.Sprite):
            def __init__(self, number):
                super().__init__()
                if number == 1:
                    self.x = 190
                    self.image = p.image.load('images/pickup_truck.png')
                    self.vel = -4
                else:
                    self.x = 460
                    self.image = p.image.load('images/van.png')
                    self.vel = 5

                self.y = HEIGHT / 2
                self.width = 100
                self.height = 150
                self.image = p.transform.scale(self.image, (self.width, self.height))
                self.rect = self.image.get_rect()
                self.mask = p.mask.from_surface(self.image)

            def update(self):
                self.movement()
                self.rect.center = (self.x, self.y)

            def movement(self):
                self.y += self.vel
                if self.y - self.height / 2 < 0:
                    self.y = self.height / 2
                    self.vel *= -1
                elif self.y + self.height / 2 > HEIGHT:
                    self.y = HEIGHT - self.height / 2
                    self.vel *= -1

        class Screen(p.sprite.Sprite):
            def __init__(self):
                super().__init__()
                self.img1 = p.image.load('Scene.png')
                self.img2 = p.image.load('You Win.png')
                self.img3 = p.image.load('You lose.png')

                self.img1 = p.transform.scale(self.img1, (WIDTH, HEIGHT))
                self.img2 = p.transform.scale(self.img2, (WIDTH, HEIGHT))
                self.img3 = p.transform.scale(self.img3, (WIDTH, HEIGHT))

                self.image = self.img1
                self.x = 0
                self.y = 0
                self.rect = self.image.get_rect()

            def update(self):
                self.rect.topleft = (self.x, self.y)

        class Flag(p.sprite.Sprite):
            def __init__(self, number):
                super().__init__()
                self.number = number

                if self.number == 1:
                    self.image = p.image.load('green flag.png')
                    self.visible = False
                    self.x = 50
                else:
                    self.image = p.image.load('green flag.png')
                    self.visible = True
                    self.x = 580

                self.y = HEIGHT / 2
                self.image = p.transform.scale2x(self.image)
                self.rect = self.image.get_rect()
                self.mask = p.mask.from_surface(self.image)

            def update(self):
                if self.visible:
                    self.collision()
                    self.rect.center = (self.x, self.y)

            def collision(self):
                global SCORE, pusa
                flag_hit = p.sprite.spritecollide(self, cat_group, False, p.sprite.collide_mask)
                if flag_hit:
                    self.visible = False
                    if self.number == 1:
                        white_flag.visible = True
                        if SCORE < 5:
                            SwitchLevel()
                        else:
                            cat_group.empty()
                            DeleteOtherItems()
                            EndScreen(1)
                    else:
                        green_flag.visible = True

        class Explosion(object):
            def __init__(self):
                self.costume = 1
                self.width = 140
                self.height = 140
                self.image = p.image.load('explosion' + str(self.costume) + '.png')
                self.image = p.transform.scale(self.image, (self.width, self.height))
                
            def explode(self, x, y):
                x = x - self.width / 2
                y = y - self.height / 2
                DeleteCat()

                while self.costume < 9:
                    self.image = p.image.load('explosion' + str(self.costume) + '.png')
                    self.image = p.transform.scale(self.image, (self.width, self.height))
                    win.blit(self.image, (x, y))
                    p.display.update()

                    self.costume += 1
                    time.sleep(0.1)

                DeleteOtherItems()
                EndScreen(0)

        def ScoreDisplay():
            global gameOn
            if gameOn:
                score_text = score_font.render(str(SCORE) + ' / 5', True, (0, 0, 0))
                win.blit(score_text, (255, 10))

        def checkFlags():
            for flag in flags:
                if not flag.visible:
                    flag.kill()
                else:
                    if not flag.alive():
                        flag_group.add(flag)

        def SwitchLevel():
            global SCORE
            if slow_car.vel < 0:
                slow_car.vel -= 1
            else:
                slow_car.vel += 1
            if fast_car.vel < 0:
                fast_car.vel -= 1
            else:
                fast_car.vel += 1
            SCORE += 1

        def DeleteCat():
            global pusa
            pusa.kill()
            screen_group.draw(win)
            car_group.draw(win)
            flag_group.draw(win)
            screen_group.update()
            car_group.update()
            flag_group.update()
            p.display.update()

        def DeleteOtherItems():
            car_group.empty()
            flag_group.empty()
            flags.clear()

        def EndScreen(n):
            global gameOn, SCORE

            gameOn = False
            if n == 0:
                bg.image = bg.img3
            elif n == 1:
                bg.image = bg.img2

           
            time.sleep(1)

            # Check for the Escape to exit the game
            waiting_for_input = True
            
            while waiting_for_input:
                for event in p.event.get():
                    if event.type == p.QUIT:
                        p.quit()
                        quit()
                    elif event.type == p.KEYDOWN:
                        if event.key == p.K_ESCAPE:
                            waiting_for_input=False
                            p.quit()
            
        WIDTH=640               
        HEIGHT = 480

        p.init()
        win = p.display.set_mode((WIDTH, HEIGHT))
        p.display.set_caption('Animal crossing')
        clock = p.time.Clock()

        SCORE = 0
        score_font = p.font.SysFont('comicsans', 80, True)

        bg = Screen()
        screen_group = p.sprite.Group()
        screen_group.add(bg)

        pusa = Pusa()
        cat_group = p.sprite.Group()
        cat_group.add(pusa)

        slow_car = Car(1)
        fast_car = Car(2)
        car_group = p.sprite.Group()
        car_group.add(slow_car, fast_car)

        green_flag = Flag(1)
        white_flag = Flag(2)
        flag_group = p.sprite.Group()
        flag_group.add(green_flag, white_flag)
        flags = [green_flag, white_flag]

        explosion = Explosion()

        gameOn = True
        run = True
        gameOn = True
        run = True
        while run:
            clock.tick(60)
            for event in p.event.get():
                if event.type == p.QUIT:
                    run = False
            screen_group.draw(win)
            ScoreDisplay()
            checkFlags()
            car_group.draw(win)
            cat_group.draw(win)
            flag_group.draw(win)
            car_group.update()
            cat_group.update()
            flag_group.update()
            screen_group.update()
            p.display.flip()
        
        


    for event in pygame.event.get():
            if event.type == QUIT:
                run = False

            pygame.display.update()

pygame.quit()
