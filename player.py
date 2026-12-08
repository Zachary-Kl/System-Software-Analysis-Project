import pygame
class Player():
    #Creating Player
    def __init__(self, type, levels):
        #Load Player Image and Set Size of it
        width = 60
        height = 60
        self.type = type

        self.image = pygame.Surface([width, height])
        player_original_image = pygame.image.load("./Sprites/PlayerModel.png")
        player_image = pygame.transform.scale(player_original_image, (width, height))

        self.image = player_image
        self.rect = self.image.get_rect()
        #Set Speed to 0
        self.vx = -1.0
        self.vy = 0.0
        self.on_floor = True

        self.current_level = 0
        self.levels = levels

    def get_level(self):
        return self.levels[self.current_level]
        
    #Player Movement
    def update(self, platforms): # in the future, pass the platforms in once and cache it. not good programming but it's fine.
        
        # friction and gravity

        

        if self.on_floor:
            if abs(self.vx) > 0.0001:
                self.vx = self.vx/1.05
            else:
                self.vx = 0

        self.rect.x += round(self.vx)
        self.rect.y += self.vy

        self.vx = min(self.vx, 5)
        self.vy = min(self.vy, 15)
        self.vx = max(self.vx, -5)


        

        self.vy+=0.2
        # hard limit for floor
        if self.rect.bottom>600:
            self.vy=0
            self.rect.bottom = 600
            self.on_floor = True


        
        

        # Collision Detection
        for block in platforms:
            if self.rect.colliderect(block.rect):
                if block.special == "next_level":
                    self.next_level()
                    continue

                overlap_left = self.rect.right - block.rect.left
                overlap_right = block.rect.right - self.rect.left
                overlap_top = self.rect.bottom - block.rect.top
                overlap_bottom = block.rect.bottom - self.rect.top

                overlap_x = min(overlap_left, overlap_right)
                overlap_y = min(overlap_top, overlap_bottom)

                if overlap_x < overlap_y:
                    # Horizontal collision
                    if self.vx > 0 and overlap_left<overlap_right:
                        self.rect.right = block.rect.left+1
                        self.vx -= self.vx/1.5
                    elif self.vx < 0:
                        self.rect.left = block.rect.right-1
                        self.vx -= self.vx/1.5


                else:
                    # Vertical collision
                    if self.vy > 0 and overlap_top<overlap_bottom:
                        # Landing on top
                        self.rect.bottom = block.rect.top
                        self.on_floor = True
                        self.vy = 0
                    elif self.vy < 0:
                        # Hitting bottom
                        self.rect.top = block.rect.bottom+1
                        self.vy = 0


                    
            

    def draw(self, screen, camera_offset=0):
        screen.blit(self.image, (self.rect.x - camera_offset, self.rect.y))

    def handle_updates(self):
        keys = pygame.key.get_pressed()
        if self.type == "WASD":
            if keys[pygame.K_w]:
                self.jump()
            if keys[pygame.K_a]:
                self.vx-=0.2
            if keys[pygame.K_d]:
                self.vx+=0.2
        if self.type == "ARROW":
            if keys[pygame.K_UP]:
                self.jump()
            if keys[pygame.K_LEFT]:
                self.vx-=0.2
            if keys[pygame.K_RIGHT]:
                self.vx+=0.2

    #Jump
    def jump(self):
        if self.on_floor and self.vy==0:
            self.vy-=8
            self.on_floor = False

    def next_level(self):
        try:
            if self.levels[self.current_level+1]:
                self.current_level += 1
                self.rect.x=0

        except:
            print("im failing")
            pass
