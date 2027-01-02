import random 
from arcade import draw_points, color, get_window
import math

def random_stars(count, space):
    return [(random.uniform(-0.5 * space, 0.5 * space),
                            random.uniform(-0.5* space, 0.5 * space))
                for _ in range(int(count))]


class Drawable:
    def draw(self):
        pass

    def distance(self, position):
        return math.inf

    def update(self, delta):
        return True

    def move(self, delta):
        pass

class Stars(Drawable):
    def __init__(self, count, size):
        self.dark = random_stars(count * 0.2, size)
        self.dim = random_stars(count * 0.3, size)
        self.normal = random_stars(count * 0.4, size)
        self.bright = random_stars(count * 0.1, size)

    def draw(self):
        old_camera = get_window().current_camera
        get_window().star_camera.use()
        draw_points(self.dark, color.GRAY, size = 3.5)
        draw_points(self.dim, color.LIGHT_GRAY, size = 5.0)
        draw_points(self.normal, color.WHITE, size = 8.0)
        draw_points(self.bright, color.WHITE, size = 10.0)
        old_camera.use()        

