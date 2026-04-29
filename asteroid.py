import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, delta):
        self.position += self.velocity * delta
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        newVelocity1 = self.velocity.rotate(angle) * 1.2
        newVelocity2 = self.velocity.rotate(-angle) * 1.2
        newRadius = self.radius - ASTEROID_MIN_RADIUS

        newAsteroid1 = Asteroid(self.position.x, self.position.y, newRadius)
        newAsteroid2 = Asteroid(self.position.x, self.position.y, newRadius)

        newAsteroid1.velocity = newVelocity1
        newAsteroid2.velocity = newVelocity2