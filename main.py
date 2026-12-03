# Game should be in a game folder to run properly
import pygame
XScale = 800
YScale = 600

from player import Player
from player import Player2

from level import *
from menu import Menu




        
    
#Main Program
class main:
    def __init__(self):
        pygame.init()
        size = [XScale, YScale]
        self.screen = pygame.display.set_mode(size)
        pygame.display.set_caption('Platformer')
        self.GameRun = False
        self.MainMenu = True
        self.mainMenu()

    def mainMenu(self):
        if self.MainMenu == True:
            clock = pygame.time.Clock()
            menu = Menu(self)
            running = True
            original_image = pygame.image.load("./Sprites/Background.png").convert_alpha()
            background_image = pygame.transform.scale(original_image, (XScale, YScale))
            self.screen.blit(background_image, (0,0))
            while running == True and self.MainMenu == True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                menu.update()
                menu.draw(self.screen)
                clock.tick(60)                
                pygame.display.flip()
            
    def mainGame(self): 
        if self.GameRun == True:
            player = Player("WASD")
            player2 = Player2("ARROW")

            #Level Import
            level_list = []
            level_list.append(Level_Test_1(player, XScale, YScale))
            level_list.append(Level_Test_2(player, XScale, YScale))
            current_level_no = 0
            current_level = level_list[current_level_no]

            player.rect.x = 340
            player.rect.y = YScale - player.rect.height
            player2.rect.x = 200
            player2.rect.y = YScale - player.rect.height

            running = True
            clock = pygame.time.Clock()

            menu = Menu(self)
            menu.toggle()
            #Main Program
            while running:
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
                
                player.update(current_level.platform_list)
                player2.update(current_level.platform_list)
                current_level.update()
                
                #Move Map if close to sides
                if player.rect.right >= 500:
                    diff = player.rect.right - 500
                    player.rect.right = 500
                    current_level.shift_world(-diff)
                    player2.rect.x -= diff
                if player.rect.left <= 120:
                    diff = 120 - player.rect.left
                    player.rect.left = 120
                    current_level.shift_world(diff)
                    player2.rect.x += diff
                    
                #Next Level
                current_position = player.rect.x + current_level.world_shift
                if current_position < current_level.level_limit:
                    player.rect.x = 120
                    if current_level_no < len(level_list)-1:
                        current_level_no += 1
                        current_level = level_list[current_level_no]
                        player.level = current_level
                        
                current_level.draw(self.screen)
                player.draw(self.screen)
                player2.draw(self.screen)
                menu.draw(self.screen)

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
