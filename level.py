

from platform_object import Platform
import pygame


#Level Loader
class Level():
    def __init__(self, player, x, y):
        self.platform_list = pygame.sprite.Group()
        self.enemy_list = pygame.sprite.Group()
        self.player = player
        self.world_shift = 0
        self.x = x
        self.y = y
        
    def update(self):
        self.platform_list.update()
        self.enemy_list.update()
        
    def draw(self, screen):
        original_image = pygame.image.load("./Sprites/Background.png").convert_alpha()
        background_image = pygame.transform.scale(original_image, (self.x, self.y))
        screen.blit(background_image, (0,0))
        self.platform_list.draw(screen)
        self.enemy_list.draw(screen)
        
    def shift_world(self, shift_x):
        self.world_shift += shift_x
        for platform in self.platform_list:
            platform.rect.x += shift_x
 
        for enemy in self.enemy_list:
            enemy.rect.x += shift_x


#Test Levels
class Level_Test_1(Level):
    def __init__(self, player, x, y):
        Level.__init__(self, player, x, y)
        self.level_limit = -1000
        #Platform Locations
        level = [[210, 70, 500, 500],
                 [210, 70, 800, 400],
                 [210, 70, 1000, 500],
                 [210, 70, 1120, 280],
                 ]
        for platform in level:
            block = Platform(platform[0], platform[1])
            block.rect.x = platform[2]
            block.rect.y = platform[3]
            block.player = self.player
            self.platform_list.add(block)
class Level_Test_2(Level):
    def __init__(self, player, x, y):
        Level.__init__(self, player, x, y)
        self.level_limit = -1000
        #Platform Locations
        level = [[210, 30, 450, 570],
                 [210, 30, 850, 420],
                 [210, 30, 1000, 520],
                 [210, 30, 1120, 280],
                 ]
        for platform in level:
            block = Platform(platform[0], platform[1])
            block.rect.x = platform[2]
            block.rect.y = platform[3]
            block.player = self.player
            self.platform_list.add(block)
