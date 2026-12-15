from platform_object import Platform
import pygame


#Level Loader
class Level():
    def __init__(self, x, y, info):
        self.platform_list = pygame.sprite.Group()
        self.x = x
        self.y = y
        original_image = pygame.image.load("./Sprites/Background.png").convert_alpha()
        self.background_image = pygame.transform.scale(original_image, (self.x*2, self.y))

        self.farthest = 0

        #Platform Locations
        level = info
        for platform in level:
            block = Platform(400, 100)
            block.rect.x = platform[0]
            block.original = block.rect.x
            self.farthest = max(platform[0]+400, self.farthest)
            block.rect.y = platform[1]
            self.platform_list.add(block)

        for i in range(10):
            wall = Platform(64, 64, "wall")
            wall.rect.x = 0
            wall.rect.y = i+(63*i)
            self.platform_list.add(wall)

        for i in range(10):
            wall = Platform(64, 64, "wall")
            wall.rect.x = self.farthest + 200
            wall.rect.y = i+(63*i)
            self.platform_list.add(wall)

        

        a = Platform(100, 100, "next_level")
        a.rect.x = self.farthest + 150
        a.original = a.rect.x
        a.rect.y = 500
        self.platform_list.add(a)


        
    def update(self):
        for platform in self.platform_list:
            platform.update()



        
    def draw(self, screen, player):
        
        camera_offset = player.rect.centerx - screen.get_width() // 2
        screen.fill((95, 205, 228))
        screen.blit(self.background_image, (-camera_offset*(screen.get_width()/self.farthest), 0))
        for platform in self.platform_list:
            screen.blit(platform.image, (platform.rect.x - camera_offset, platform.rect.y))
        




