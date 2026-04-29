import pygame
from circleshape import CircleShape
from shot import Shot
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN


class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0.0
        self.cooldown = 0.0
        self.poly = self.triangle()
    
    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.poly, LINE_WIDTH)
    
    def update(self, delta):
        self.poly = self.triangle()
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-delta)
        if keys[pygame.K_d]:
            self.rotate(delta)
        if keys[pygame.K_w]:
            self.move(delta)
        if keys[pygame.K_s]:
            self.move(-delta)
        if self.cooldown <= 0:
            if keys[pygame.K_SPACE]:
                self.shoot()
                self.cooldown = PLAYER_SHOOT_COOLDOWN
        else:
            self.cooldown -= delta

    def rotate(self, delta):
        self.rotation += PLAYER_TURN_SPEED * delta
    
    def move(self, delta):
        self.position += pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SPEED * delta
    
    def shoot(self):
        shot = Shot(self.poly[0].x, self.poly[0].y)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED