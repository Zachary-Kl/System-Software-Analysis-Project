# particle handler for creating and rendering particles
import pygame
import random

class particle_handler:
    def __init__(self):
        self.particles = []

    def draw(self, screen, camera_offset=0):
        for particle in self.particles:
            particle.draw(screen, camera_offset)

    def update(self):
        self.particles = [particle for particle in self.particles if particle.update()]

    def create_particle(self, position, color = (255,255,255)):
        self.particles.append(particle(color, position))



class particle:
    def __init__(self, fill_color, position, vx=None, vy=None):
        self.vx = random.randint(-100, 100) / 50 if vx is None else vx
        self.vy = random.randint(-100, 100) / 50 if vy is None else vy
        self.fill = fill_color
        self.pos = [position[0], position[1]]
        self.life = 100

    def draw(self, screen, camera_offset=0):
        pygame.draw.circle(
            screen,
            self.fill,
            (round(self.pos[0] - camera_offset), round(self.pos[1])),
            3,
        )

    def update(self):
        self.pos[0] += self.vx
        self.pos[1] += self.vy

        self.vy += 0.1 # gravity

        self.life -=1
        if self.life<0:
            return False

        return self.pos[1] <= 1000