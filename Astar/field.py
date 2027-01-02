from arcade import color, draw_lines, draw_points
from pyglet.math import Vec2
from stars import Drawable
from rater import Rater
import math

def vector_field(ship, radar):
    result = Vec2(0,0)
    for body in radar:
        if body is not ship:
            result += body.field_vector(ship)
    return result

class FieldOverlay(Drawable):
    
    def __init__(self, ship, color=color.WHITE, grid=range(-500,500,25), scale=0.1):
        self.ship = ship
        self.color=color
        self.grid = grid 
        self.scale = scale
        self.lines = []
        self.points = []
        self.rate_limiter = Rater(1.0, self.refresh)

    def draw(self):
        draw_lines(self.lines, self.color, line_width=1)
        draw_points(self.points, self.color, size=3)

    def update(self, delta):
        self.rate_limiter.update(delta)
        return True

    def refresh(self):        
        store_pos = self.ship.position   # TODO instead do body.field_vector with a position, velocity, radius paramters
        self.lines = []
        self.points = []
        center = self.ship.position
        for y in self.grid:
            for x in self.grid: 
                pos = Vec2(center[0] + x, center[1] + y)
                self.ship.position = pos
                v = vector_field(self.ship, self.ship.space.sprites) * self.scale
                self.lines.append((pos.x, pos.y))
                self.lines.append((pos.x + v.x, pos.y + v.y))
                self.points.append((pos.x + v.x, pos.y + v.y))
        self.ship.position = store_pos
        return True 
    
    def compute_field_at(self, pos):
        return Vec2(3,-3)