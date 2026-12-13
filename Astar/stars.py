import random 
from arcade import draw_points, color, get_window

class Stars:
    def random(count, size):
        return [(random.uniform(-0.5 * size, 0.5 * size),
                                random.uniform(-0.5* size, 0.5 * size))
                    for _ in range(int(count))]

    def __init__(self, count, size):
        self.dark = Stars.random(count * 0.2, size)
        self.dim = Stars.random(count * 0.3, size)
        self.normal = Stars.random(count * 0.4, size)
        self.bright = Stars.random(count * 0.1, size)

    def draw(self):
        get_window().star_camera.use()
        draw_points(self.dark, color.GRAY, size = 1.0)
        draw_points(self.dim, color.LIGHT_GRAY, size = 1.0)
        draw_points(self.normal, color.WHITE, size = 1.0)
        draw_points(self.bright, color.WHITE, size = 2.0)
        get_window().camera.use()        

    def update(self, delta):
        return True