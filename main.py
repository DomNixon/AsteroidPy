import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state
from player import Player

def main():
    print("Starting Asteroids with pygame version:(%s) " % pygame.version.ver)
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    gameloop = True
    black = 0,0,0
    game_clock = pygame.time.Clock()
    dt = 0
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, PLAYER_RADIUS)
    
    while gameloop:
       log_state()
       for event in pygame.event.get():
           if event.type == pygame.QUIT:
               return
       screen.fill((0,0,0))
       dt = game_clock.tick(60) 
       # print(dt)
       player.draw(screen)
       player.update(dt)
       pygame.display.flip()


if __name__ == "__main__":
    main()
