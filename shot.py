from constants import LINE_WIDTH, SHOT_RADIUS
from circleshape import *
class shot(CircleShape):
    def __init__(self,position):
        super().__init__(position.x, position.y, SHOT_RADIUS)

    def draw(self, screen):
        pygame.draw.circle(screen, "white" , self.position, SHOT_RADIUS, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)