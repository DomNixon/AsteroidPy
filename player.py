from circleshape import CircleShape
from constants import PLAYER_RADIUS, PLAYER_SHOOT_COOLDOWN_SECONDS,  SHOT_RADIUS,  PLAYER_SHOOT_SPEED, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED
import pygame
from shot import Shot  # Make sure to import the Shot class

class Player(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
        
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)
    
    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c] 

    def update(self, dt):
        self.cooldown = self.cooldown -  dt
        
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(dt)
        if keys[pygame.K_d]:
            self.rotate(0 - dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(0 - dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

    def rotate (self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move (self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self):
        if self.cooldown < 0:
            self.cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
            shot_position = self.position  # Get the player's current position
            shot_velocity = pygame.Vector2(0, -1).rotate(self.rotation) * PLAYER_SHOOT_SPEED  # Set shot velocity
            shot = Shot(shot_position.x, shot_position.y, SHOT_RADIUS)
            shot.velocity = shot_velocity  # Set shot velocity
            return shot  # Return the shot instance

