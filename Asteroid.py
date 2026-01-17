from circleshape import *
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white" , self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        random_tilt = random.uniform(20, 50)
        vectore1 = self.velocity.rotate(random_tilt)
        vectore2 = self.velocity.rotate(-random_tilt)
        radius = self.radius - ASTEROID_MIN_RADIUS
        asteriod1 = Asteroid(self.position.x, self.position.y, radius)
        asteriod2 = Asteroid(self.position.x, self.position.y, radius)
        asteriod1.velocity = vectore1 * 1.2
        asteriod2.velocity = vectore2 * 1.2
        