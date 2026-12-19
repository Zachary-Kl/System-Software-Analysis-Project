from platform_object import Platform
import pygame
import random

#Level Loader
class Level():
    def __init__(self, x, y, info):
        self.platform_list = pygame.sprite.Group()
        self.x = x
        self.y = y
        original_image = pygame.image.load("./Sprites/Background.png").convert_alpha()
        self.background_image = pygame.transform.scale(original_image, (self.x*2, self.y))
        platform_size = (400, 100)
        lower_platform_image = pygame.image.load("./Sprites/lower_platform.png").convert_alpha()
        self.lower_platform_image = pygame.transform.scale(lower_platform_image, platform_size)
        self.farthest = 0

        #Platform Locations
        level = info
        for platform in level:
            block = Platform(*platform_size)
            block.rect.x = platform[0]
            block.original = block.rect.x
            self.farthest = max(platform[0]+400, self.farthest)
            block.rect.y = platform[1]
            self.platform_list.add(block)

            lower_height = self.y - block.rect.bottom
            if lower_height > 0:
                lower_block = Platform(platform_size[0], lower_height, "lower_platform")
                lower_block.rect.topleft = (block.rect.x, block.rect.bottom)
                self.platform_list.add(lower_block)

            # add grass randomly on platforms

            for i in range(5):
                if random.randint(1, 3) == 3:
                    decor = Platform(32*2, 32*2, "decor", random.choice(["grass", "flower", "short_grass"]))
                    decor.rect.bottom = block.rect.top
                    decor.rect.centerx = block.rect.centerx + (random.randint(0, 300) - 150)
                    self.platform_list.add(decor)

        # add grass randomly on floor
        for i in range(self.farthest//64):
            if random.randint(1, 3) == 3:
                decor = Platform(32*2, 32*2, "decor", random.choice(["grass", "flower", "short_grass"]))
                decor.rect.bottom = 600
                decor.rect.centerx = (i*64) + (random.randint(0, 30) - 15)
                self.platform_list.add(decor)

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
            if platform.special is None:
                lower_y = platform.rect.bottom
                while lower_y < self.y:
                    tile_height = min(self.lower_platform_image.get_height(), self.y - lower_y)
                    screen.blit(
                        self.lower_platform_image,
                        (platform.rect.x - camera_offset, lower_y),
                        pygame.Rect(0, 0, self.lower_platform_image.get_width(), tile_height),
                    )
                    lower_y += tile_height
        for platform in self.platform_list:
            if platform.special != "lower_platform":
                screen.blit(platform.image, (platform.rect.x - camera_offset, platform.rect.y))
        
