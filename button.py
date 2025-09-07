import pygame

height = 500
width = 800

pygame.init()

screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("BAI GAMES")

game1_image = pygame.image.load("racing.png").convert_alpha()
game2_image = pygame.image.load("doodlejump.png").convert_alpha()
game3_image = pygame.image.load("animal.png").convert_alpha()



class Button():
    def __init__(self, x, y, image,scale):
        width=image.get_width()
        height=image.get_height()
        self.image = pygame.transform.scale(image,(int(width*scale),int(height*scale)))
        self.rect = self.image.get_rect()
        self.rect.topleft = (x,y)
        self.clicked = False  # Initialize the clicked attribute

    def draw(self,surface):
        action = False
        pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] == 1 and not self.clicked:
                self.clicked = True
                action = True

        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False

        surface.blit(self.image, (self.rect.x, self.rect.y))
        return action
    
    


