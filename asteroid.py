import pygame
from circleshape import CircleShape
from constants import *
from logger import log_event
import random
class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)

    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)
        
    def update(self,dt):
        self.position +=  self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid split")
        
        vec_astr1 = self.velocity.rotate(random.uniform(20,50))
        vec_astr2 = self.velocity.rotate(random.uniform(20,50))
        
        new_rad = self.radius - ASTEROID_MIN_RADIUS
        
        astr1 = Asteroid(self.position.x,self.position.y,new_rad)
        astr1.velocity = vec_astr1 * 1.2
        astr2 = Asteroid(self.position.x, self.position.y,new_rad)
        astr2.velocity = vec_astr2 * 1.2
        
              