import pygame
import sys
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shots import Shot


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shotss = pygame.sprite.Group()
    
    Shot.containers = (shotss,updatable,drawable)
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    af = AsteroidField()
    plyr = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
     
    pygame.init()
    clk = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        screen.fill("black")
        for drawables in drawable:
            drawables.draw(screen)
        
        dt = clk.tick(60) / 1000
        updatable.update(dt)

        for astr in asteroids:
            for shot in shotss:
                if shot.collides_with(astr):
                    log_event("asteroid shot")
                    shot.kill()
                    astr.split()
                
        for obj in asteroids:
            if obj.collides_with(plyr):
                log_event("player_hit")
                print("game OVer")
                sys.exit()
                


                    
        
        pygame.display.flip()
        

if __name__ == "__main__":
    main()
