from arcade import Window, SpriteList, csscolor, Camera2D, types
from control import Dummy

class Window(Window):
    """
    Main application class.
    """

    def __init__(self, **kwargs):
        # Call the parent class to set up the window
        width = kwargs.get('width', 500)
        height = kwargs.get('height', width)
        super().__init__(width, height,
                        kwargs.get('title','game'))
        self.background_color = kwargs.get('bg',csscolor.BLACK)
        self.sprites=SpriteList()
        self.set_exclusive_mouse(exclusive=True)
        self.camera = Camera2D(
            projection=types.LBWH(-width//2, -height//2, width, height),
            position=(0, 0),
            zoom=1.0,
        )
        self.controller = Dummy()

    def control(self, controller):
        self.controller = controller

    def on_mouse_motion(self, x, y, dx, dy):
        """ Handle Mouse Motion """
        self.controller.vertical(dy)
        self.controller.horizontal(dx)

    def on_update(self, delta):
        self.controller.update(delta)
        
    def on_draw(self):
        """Render the screen."""

        self.clear()
        self.camera.use()
        self.sprites.draw()

    def add_sprite(self, sprite):
        self.sprites.append(sprite)