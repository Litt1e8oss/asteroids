import random
from circleshape import *
from constants import *
from logger import log_event
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS: return
        log_event("asteroid_split")
        angle = random.uniform(20,50)
        vector_1 = self.velocity.rotate(angle)
        vector_2 = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        Ast_1 = Asteroid(self.position[0], self.position[1], new_radius)
        Ast_2 = Asteroid(self.position[0], self.position[1], new_radius)
        Ast_1.velocity = vector_1 * 1.2
        Ast_2.velocity = vector_2 * 1.2