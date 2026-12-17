import pygame



class Menu:
    def __init__(self, main):
        self.active = True
        self.buttons = []
        self.main = main
        self.settings_open = False
        self.level_amount_text = str(main.get_chosen_level_amount())
        self.settings_error = ""
        self.buttons.append(Button(20, 20, 80, 40, "Start", lambda: self.main.startGame()))
        self.buttons.append(Button(20, 80, 80, 40, "Menu", lambda: self.main.stopGame()))
        self.buttons.append(Button(20, 140, 80, 40, "Settings", self.open_settings))
        self.buttons.append(Button(20, 200, 80, 40, "Quit", lambda: pygame.event.post(pygame.event.Event(pygame.QUIT))))
        self.font = pygame.font.SysFont('Arial', 20)

    def toggle(self, isActive = None):
        if isActive == None:
            self.active = not self.active
        else:
            self.active = isActive

    def open_settings(self):
        self.settings_open = True
        self.level_amount_text = str(self.main.get_chosen_level_amount())
        self.settings_error = ""
        pygame.key.start_text_input()

    def close_settings(self):
        self.settings_open = False
        self.settings_error = ""
        pygame.key.stop_text_input()

    def apply_settings(self):
        try:
            amount = int(self.level_amount_text)
        except ValueError:
            self.settings_error = "Enter a whole number."
            return False

        if amount < 1:
            self.settings_error = "Level amount must be 1 or greater."
            return False
        if amount > 999:
            self.settings_error = "Level amount must be less than 1000."
            return False

        self.main.set_chosen_level_amount(amount)
        self.settings_error = ""
        return True

    def update(self, events):
        if not self.settings_open:
            for button in self.buttons:
                button.process()
        else:
            for event in events:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.close_settings()
                    elif event.key == pygame.K_BACKSPACE:
                        self.level_amount_text = self.level_amount_text[:-1]
                    elif event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                        if self.apply_settings():
                            self.close_settings()
                            self.main.stopGame()
                elif event.type == pygame.TEXTINPUT:
                    if event.text.isdigit():
                        self.level_amount_text += event.text
                        self.settings_error = ""

    
    def draw(self, screen, time1, time2, level1=None, level2=None):
        if self.active:
            for button in self.buttons:
                button.draw(screen)
        if self.settings_open:
            panel = pygame.Surface((360, 220))
            panel.fill((235, 235, 235))
            pygame.draw.rect(panel, (40, 40, 40), panel.get_rect(), 3)

            title = self.font.render("Settings", True, (20, 20, 20))
            prompt = self.font.render("Level amount (1 or greater):", True, (20, 20, 20))
            panel.blit(title, (20, 15))
            panel.blit(prompt, (20, 55))

            pygame.draw.rect(panel, (255, 255, 255), (20, 90, 320, 40), 0)
            pygame.draw.rect(panel, (80, 80, 80), (20, 90, 320, 40), 2)
            amount = self.font.render(self.level_amount_text, True, (20, 20, 20))
            panel.blit(amount, (30, 100))

            instructions = self.font.render("Enter to apply  -  Esc to return if in game", True, (80, 80, 80))
            panel.blit(instructions, (20, 145))
            if self.settings_error:
                error = self.font.render(self.settings_error, True, (180, 30, 30))
                panel.blit(error, (20, 180))

            screen.blit(panel, (screen.get_width() // 2 - 180, screen.get_height() // 2 - 110))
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
