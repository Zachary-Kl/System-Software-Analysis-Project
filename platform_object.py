import pygame


#Platform
class Platform(pygame.sprite.Sprite):
    def __init__(self, width, height, special = None, decor_type = None):
        super().__init__()
        if special == None:
            platform_original_image = pygame.image.load("./Sprites/Platform.png")
        elif special == "next_level":
            platform_original_image = pygame.image.load("./Sprites/PlatformSpecial.png")
        elif special == "wall":
            platform_original_image = pygame.image.load("./Sprites/barrier.png")
        elif special == "lower_platform":
            platform_original_image = pygame.Surface((width, height), pygame.SRCALPHA)
        elif special == "decor":
            platform_original_image = pygame.image.load(f"./Sprites/{decor_type}.png").convert_alpha()
            
        platform_image = pygame.transform.scale(platform_original_image, (width, height))
        self.image = platform_image
        self.rect = self.image.get_rect()
        self.special = special

    def update(self):
        super().update()
        if self.special:
            return self.special
