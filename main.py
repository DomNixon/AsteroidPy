import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print("Starting Asteroids with pygame version:(%s) " % pygame.version.ver)
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    AsteroidField.containers = (updatable,)
    field = AsteroidField()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers =(shots, updatable, drawable)
   
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, PLAYER_RADIUS)
    
    dt = 0
    
    while True:
       log_state()
       
       for event in pygame.event.get():
           if event.type == pygame.QUIT:
               return

       updatable.update(dt)  
       field.update(dt)      

       screen.fill("black")

       # asteroids.draw(screen)

       for obj in drawable:
            obj.update(dt)
            obj.draw(screen)
       for asteroid in asteroids: 
            if  asteroid.collides_with(player):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
                
       # New loop for collision between shots and asteroids
       for shot in shots:
           for asteroid in asteroids:
               if asteroid.collides_with(shot):
                   log_event("asteroid_shot")
                   asteroid.kill()  # Ensure that kill() functionality is correct
                   shot.kill()                

       pygame.display.flip()
       
       dt = game_clock.tick(60) / 1000

if __name__ == "__main__":
    main()
