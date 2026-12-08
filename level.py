from platform_object import Platform
import pygame


#Level Loader
class Level():
    def __init__(self, x, y, info):
        self.platform_list = pygame.sprite.Group()
        self.x = x
        self.y = y
        original_image = pygame.image.load("./Sprites/Background.png").convert_alpha()
        self.background_image = pygame.transform.scale(original_image, (self.x, self.y))

        #Platform Locations
        level = info
        for platform in level:
            block = Platform(platform[0], platform[1])
            block.rect.x = platform[2]
            block.original = block.rect.x
            block.rect.y = platform[3]
            self.platform_list.add(block)

        a = Platform(210, 70, "next_level")
        a.rect.x = 1300
        a.original = a.rect.x
        a.rect.y = 550
        self.platform_list.add(a)


        
    def update(self):
        for platform in self.platform_list:
            platform.update()



        
    def draw(self, screen, player):
        screen.blit(self.background_image, (0, 0))
        camera_offset = player.rect.centerx - screen.get_width() // 2
        for platform in self.platform_list:
            screen.blit(platform.image, (platform.rect.x - camera_offset, platform.rect.y))
        




