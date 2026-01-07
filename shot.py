from circleshape import CircleShape
from constants import LINE_WIDTH
import pygame

class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)
        self.x = x
        self.y = y
        self.radius = radius
        self.velocity = pygame.Vector2(0,0)

                # Initialize rect for drawing and collision detection
        self.rect = pygame.Rect(x - radius, y - radius, radius * 2, radius * 2)  

    def draw(self, screen):
        pygame.draw.circle(screen, "white", (self.x, self.y),self.radius, LINE_WIDTH)

    def update(self, dt):
        # Calculate the change in position vector
        delta_position = self.velocity * dt 
        
        # Update the x position using only the x component of the change
        self.x += delta_position.x 
        
        # Update the y position using only the y component of the change
        self.y += delta_position.y 
        
        # Crucially, update the pygame rect's center for drawing/collision
        self.rect.center = (self.x, self.y)
