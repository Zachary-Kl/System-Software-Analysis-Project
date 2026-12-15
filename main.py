# Game should be in a game folder to run properly
import pygame
XScale = 800
YScale = 600

from player import Player

from level import *
from menu import Menu
import random
from particles import particle_handler

def create_random_level(XScale, Yscale):
    height1 = 450
    height2 = 410
    height3 = 370
    height4 = 330
    height5 = 290
    maxheight = 250
    platformdistance = 300
    return [[250, 450],
    [random.randint(3*platformdistance,4*platformdistance), random.randint(height2,height1)],
    [random.randint(5*platformdistance,6*platformdistance), random.randint(height3,height2)],
    [random.randint(7*platformdistance,8*platformdistance), random.randint(height4,height3)],
    [random.randint(9*platformdistance,10*platformdistance), random.randint(height5,height4)],
    [random.randint(11*platformdistance,12*platformdistance), random.randint(maxheight,height5)],
    [random.randint(13*platformdistance,14*platformdistance), random.randint(height3,height2)],
    [random.randint(15*platformdistance,16*platformdistance), random.randint(height4,height3)],
    [17*platformdistance, height2],
    ]

        
    
#Main Program
class main:
    def __init__(self):
        pygame.init()
        self.size = [XScale*2, YScale]
        self.screen = pygame.display.set_mode(self.size)
        self.screen1 = pygame.Surface((XScale, YScale))
        self.screen2 = pygame.Surface((XScale, YScale))
        

        pygame.display.set_caption('Platformer')
        self.GameRun = False
        self.MainMenu = True

        self.mainMenu()
        

    def mainMenu(self):
        if self.MainMenu == True:
            clock = pygame.time.Clock()
            menu = Menu(self)
            running = True
            original_image = pygame.image.load("./Sprites/title_background.png").convert_alpha()
            background_image = pygame.transform.scale(original_image, self.size)
            title = pygame.image.load("./Sprites/title.png").convert_alpha()
            title = pygame.transform.scale(title, (600, 300))
            self.screen.blit(background_image, (0,0))
            self.screen.blit(title, (200, 100))
            while running == True and self.MainMenu == True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                menu.update()
                menu.draw(self.screen, "", "")
                clock.tick(60)
                pygame.display.flip()
            
    def mainGame(self):
        frames = 0
        if self.GameRun == True:
            level_list = []
            for i in range(10):
                level_list.append(Level(XScale, YScale, create_random_level(XScale, YScale)))
            

            
            particles1 = particle_handler()
            particles2 = particle_handler()

            player = Player("WASD", level_list, particles1)
            player2 = Player("ARROW", level_list, particles2)

            player.rect.x = 340
            player.rect.y = YScale - player.rect.height
            player2.rect.x = player.rect.x
            player2.rect.y = player.rect.y

            

            running = True
            clock = pygame.time.Clock()

            menu = Menu(self)
            menu.toggle()
            #Main Program
            while running:
                frames += 1
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False

                    if pygame.key.get_pressed()[pygame.K_ESCAPE]:
                        # menu
                        menu.toggle()

                    #Movement Key Presses
                player.handle_updates()
                player2.handle_updates()
                menu.update()
                particles1.update()
                particles2.update()
                
                player.update(player.get_level().platform_list, frames)
                player2.update(player2.get_level().platform_list, frames)
                player.get_level().update()
                player2.get_level().update()

                #Next Level
                

                player.get_level().draw(self.screen1, player)
                player2.get_level().draw(self.screen2, player2)
                player.draw(self.screen1, player.rect.centerx - XScale // 2)
                player2.draw(self.screen2, player2.rect.centerx - XScale // 2)
                particles1.draw(self.screen1, player.rect.centerx - XScale // 2)
                particles2.draw(self.screen2, player2.rect.centerx - XScale // 2)
                self.screen.blit(self.screen1, (0, 0))
                self.screen.blit(self.screen2, (XScale, 0))
                pygame.draw.line(self.screen, (0, 0, 0), (XScale, 0), (XScale, YScale), 2)
                menu.draw(
                    self.screen,
                    str(round(player.time, 2)),
                    str(round(player2.time, 2)),
                    player.current_level + 1,
                    player2.current_level + 1,
                )

                clock.tick(60)
                pygame.display.flip()
        pygame.quit()


    def startGame(self):
        self.MainMenu = False
        self.GameRun = True
        self.mainGame()

    def stopGame(self):
        self.MainMenu = True
        self.GameRun = False
        self.mainMenu()


if __name__ == "__main__":
    main()
