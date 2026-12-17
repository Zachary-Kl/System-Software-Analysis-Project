import pygame
class Player():
    #Creating Player
    def __init__(self, type, levels, particles):
        #Load Player Image and Set Size of it
        width = 13*2
        height = 32*2
        self.type = type

        self.particles = particles

        self.image = pygame.Surface([width, height])
        player_original_image = pygame.image.load("./Sprites/PlayerModel.png")
        player_image = pygame.transform.scale(player_original_image, (width, height))

        self.image = player_image
        self.rect = self.image.get_rect()
        #Set Speed to 0
        self.vx = 0
        self.vy = 0.0
        self.on_floor = True
        self.flip = False
        self.time = 0 
        self.finished = False

        self.current_level = 0
        self.levels = levels

        self.dash_cooldown = 0

    def get_level(self):
        return self.levels[self.current_level]
        
    #Player Movement
    def update(self, platforms, frames): # in the future, pass the platforms in once and cache it. not good programming but it's fine.
        
        # friction and gravity
        if self.dash_cooldown > 0:
            self.dash_cooldown -=1

        if not self.finished:
            self.time += 1/60 # one frame's worth of time

        

        if self.on_floor:
            if abs(self.vx) > 0.0001:
                self.vx = self.vx/1.05
                if frames%3==0:
                    self.particles.create_particle((self.rect.centerx, self.rect.bottom), (106, 190, 48))
            else:
                self.vx = 0

        self.on_floor = False
        self.vx = max(min(self.vx, 7), -7)
        self.vy = min(self.vy, 15)

        dx = round(self.vx)
        self.rect.x += dx
        for block in platforms:
            if block.special == "next_level" or not self.rect.colliderect(block.rect):
                continue
            if block.special == "decor":
                continue

            if dx > 0:
                self.rect.right = block.rect.left
                self.vx = 0
            elif dx < 0:
                self.rect.left = block.rect.right
                self.vx = 0

        dy = round(self.vy)
        self.rect.y += dy
        if self.dash_cooldown <30:
            self.vy += 0.2
        else:
            self.particles.create_particle((self.rect.centerx, self.rect.centery), (255, 255, 255))
        # hard limit for floor
        if self.rect.bottom>600:
            self.vy=0
            self.rect.bottom = 600
            self.on_floor = True

        for block in platforms:
            if not self.rect.colliderect(block.rect):
                continue
            if block.special == "next_level":
                continue
            if block.special == "decor":
                continue

            if dy > 0:
                self.rect.bottom = block.rect.top
                self.on_floor = True
                self.vy = 0
            elif dy < 0:
                self.rect.top = block.rect.bottom
                self.vy = 0

        if dy >= 0:
            for block in platforms:
                if (
                    block.special != "next_level"
                    and self.rect.bottom == block.rect.top
                    and self.rect.right > block.rect.left
                    and self.rect.left < block.rect.right
                ):
                    self.on_floor = True
                    self.vy = 0
                    break

        for block in platforms:
            if block.special == "next_level" and self.rect.colliderect(block.rect):
                previous_level = self.current_level
                self.next_level()
                if self.current_level != previous_level:
                    return

    def draw(self, screen, camera_offset=0):
        if self.flip:
            other = pygame.transform.flip(self.image, True, False)
            screen.blit(other,(self.rect.x - camera_offset, self.rect.y))
        else:
            screen.blit(self.image, (self.rect.x - camera_offset, self.rect.y))

    def handle_updates(self):
        keys = pygame.key.get_pressed()
        if self.type == "WASD":
            if keys[pygame.K_w]:
                self.jump()
            if keys[pygame.K_s]:
                self.vy+=0.5
            if keys[pygame.K_a]:
                self.flip = True
                self.vx-=0.2
            if keys[pygame.K_d]:
                self.flip = False
                self.vx+=0.2
            if keys[pygame.K_LSHIFT]:
                if self.dash_cooldown==0:
                    if not self.flip:
                        self.vx = 12
                    else:
                        self.vx = -12
                    self.vy = 0
                    self.dash_cooldown = 60

                    for i in range(10):
                        self.particles.create_particle((self.rect.centerx, self.rect.centery), (255, 255, 255))
                    
            if keys[pygame.K_r]:
                self.rect.x = 340
                self.rect.bottom = 400
                self.vx = 0
                self.vy = 0



        if self.type == "ARROW":
            if keys[pygame.K_UP]:
                self.jump()
            if keys[pygame.K_DOWN]:
                self.vy+=0.5
            if keys[pygame.K_LEFT]:
                self.flip = True
                self.vx-=0.2
            if keys[pygame.K_RIGHT]:
                self.flip = False
                self.vx+=0.2

            if keys[pygame.K_RSHIFT]:
                if self.dash_cooldown==0:
                    if not self.flip:
                        self.vx = 12
                    else:
                        self.vx = -12
                    self.vy = 0
                    self.dash_cooldown = 60

                    for i in range(10):
                        self.particles.create_particle((self.rect.centerx, self.rect.centery), (255, 255, 255))
                    
            if keys[pygame.K_l]:
                self.rect.x = 340
                self.rect.bottom = 400
                self.vx = 0
                self.vy = 0

    #Jump
    def jump(self):
        if self.on_floor and self.vy==0:
            self.vy-=8
            self.on_floor = False

    def next_level(self):
        try:
            if self.current_level == len(self.levels)-1:
                self.finished = True
                return
            elif self.levels[self.current_level+1]:
                self.current_level += 1
                self.rect.x=64
                for i in range(20):
                    self.particles.create_particle((self.rect.centerx, self.rect.centery), (27, 27, 166))
        except:
            print("im failing")
            pass
