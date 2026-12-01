import pygame


#Platform
class Platform(pygame.sprite.Sprite):
    def __init__(self, width, height):
        super().__init__()
        platform_original_image = pygame.image.load("./Sprites/Platform.png")
        platform_image = pygame.transform.scale(platform_original_image, (width, height))
        self.image = platform_image
        self.rect = self.image.get_rect()
