from circleshape import *
from player import *
from constants import *
import random 

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        # self.x = x
        # self.y = y
        # self.radius = radius

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            rand_angle = random.uniform(20, 50)
            rand_angle = self.velocity.rotate(rand_angle)
            new_rad = self.radius - ASTEROID_MIN_RADIUS

            new_asteroid_a = Asteroid(self.position.x, self.position.y, new_rad)
            new_asteroid_a.velocity = rand_angle * 1.2

            new_asteroid_b = Asteroid(self.position.x, self.position.y, new_rad)
            new_asteroid_b.velocity = -rand_angle * 1.2

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=2)

    def update(self, dt):
        self.position += self.velocity * dt