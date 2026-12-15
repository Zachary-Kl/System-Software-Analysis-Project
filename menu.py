import pygame



class Menu:
    def __init__(self, main):
        self.active = True
        self.buttons = []
        self.main = main
        self.buttons.append(Button(20, 20, 80, 40, "Start", lambda: self.main.startGame()))
        self.buttons.append(Button(20, 80, 80, 40, "Menu", lambda: self.main.stopGame()))
        self.buttons.append(Button(20, 140, 80, 40, "Quit", lambda: pygame.event.post(pygame.event.Event(pygame.QUIT))))
        self.font = pygame.font.SysFont('Arial', 20)

    def toggle(self, isActive = None):
        if isActive == None:
            self.active = not self.active
        else:
            self.active = isActive

    def update(self):
        for button in self.buttons:
            button.process()

    
    def draw(self, screen, time1, time2, level1=None, level2=None):
        if self.active:
            for button in self.buttons:
                button.draw(screen)
        self.timer1 = self.font.render(time1, True, (10, 20, 20))
        screen.blit(self.timer1, (700, 20))
        self.timer2 = self.font.render(time2, True, (10, 20, 20))
        screen.blit(self.timer2, (1500, 20))
        if level1 is not None:
            self.level1 = self.font.render(f"Level: {level1}", True, (10, 20, 20))
            screen.blit(self.level1, (700, 50))
        if level2 is not None:
            self.level2 = self.font.render(f"Level: {level2}", True, (10, 20, 20))
            screen.blit(self.level2, (1500, 50))
        

    def setScreen(self, screen):
        self.main.switchScreen(screen)




class Button():
    def __init__(self, x, y, width, height, buttonText='Button', onclickFunction=None, onePress=False):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.onclickFunction = onclickFunction
        self.onePress = onePress
        self.alreadyPressed = False
        self.font = pygame.font.SysFont('Arial', 20)

        self.fillColors = {
            'normal': "#A2A2A2",
            'hover': '#666666',
            'pressed': '#333333',
        }
        self.buttonSurface = pygame.Surface((self.width, self.height))
        self.buttonRect = pygame.Rect(self.x, self.y, self.width, self.height)

        self.buttonSurf = self.font.render(buttonText, True, (20, 20, 20))

    def draw(self, screen):
        self.buttonSurface.blit(self.buttonSurf, [
            self.buttonRect.width/2 - self.buttonSurf.get_rect().width/2,
            self.buttonRect.height/2 - self.buttonSurf.get_rect().height/2
        ])
        screen.blit(self.buttonSurface, self.buttonRect)
        pass

    def process(self):
        mousePos = pygame.mouse.get_pos()
        self.buttonSurface.fill(self.fillColors['normal'])
        if self.buttonRect.collidepoint(mousePos):
            self.buttonSurface.fill(self.fillColors['hover'])
            if pygame.mouse.get_pressed(num_buttons=3)[0]:
                self.buttonSurface.fill(self.fillColors['pressed'])
                if self.onePress:
                    self.onclickFunction()
                elif not self.alreadyPressed:
                    self.onclickFunction()
                    self.alreadyPressed = True
            else:
                self.alreadyPressed = False
