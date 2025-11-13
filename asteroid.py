import pygame
import random
from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, ASTEROID_MIN_RADIUS
from logger import log_state, log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt 

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        split_angle = random.uniform(20, 50)
        split_velocity_pos_angle = self.velocity.rotate(split_angle)
        split_velocity_neg_angle = self.velocity.rotate(-split_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid_pos = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_neg = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid_pos.velocity = split_velocity_pos_angle*1.2
        asteroid_neg.velocity = split_velocity_neg_angle*1.2