from circleshape import CircleShape
from constants import LINE_WIDTH
import pygame

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)
        self.x = x
        self.y = y
        self.radius = radius
        self.velocity = pygame.Vector2(0,0)

        self.rect = pygame.Rect(x - radius, y - radius, radius * 2, radius *2)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        # Calculate the change in position vector
        self.position += self.velocity * dt
