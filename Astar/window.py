from arcade import Window, set_background_color, csscolor, Camera2D, types, gui
from control import Dummy
from hud import HUD
from pyglet.math import Vec2
from space import  space
from shop import Shop

class StarWindow(Window):
    """
    Main application class.
    """

    def __init__(self, ship=None, **kwargs):
        # Call the parent class to set up the window
        width = kwargs.get('width', None)
        height = kwargs.get('height', width)

        if width is None or height is None:
            width = 1920
            height = 1080
            fullscreen = True
        else:
            fullscreen = False
        super().__init__(width=width, height=height,
                        title=kwargs.get('title','game'),
                        fullscreen=fullscreen,
                        vsync=True)
        
        set_background_color(kwargs.get('bg', csscolor.BLACK))
        self.views = dict(
            hud=HUD(ship),
            shop=Shop(ship)
            # TODO menu 
        )        
        self.show_view(self.views['hud'])
        self.paused = False 

        self.camera = Camera2D(
            projection=types.LBWH(-width//2, -height//2, width, height),
            position=(0, 0),
            zoom=1.0,
        )
        self.star_camera = Camera2D(
            projection=types.LBWH(-width//2, -height//2, width, height),
            position = (0,0),
            zoom=1.0,
        )
        self.star_perspective = 0.2

        self.camera.use()        
        self.controller = Dummy()

    def control(self, controller):
        self.controller = controller

    def on_mouse_motion(self, x, y, dx, dy):
        """ Handle Mouse Motion """
        self.controller.vertical(dy)
        self.controller.horizontal(dx)

    def on_mouse_press(self, x, y, button, modifiers):
        self.controller.button_down(button, modifiers)

    def on_mouse_release(self, x, y, button, modifiers):
        self.controller.button_up(button, modifiers)

    def on_key_press(self, symbol, modifiers):
        self.controller.button_down(symbol, modifiers)

    def on_key_release(self, symbol, modifiers):
        if symbol==ord(' ' ):
            self.show_view(self.views['shop'])
            self.paused = True
        self.controller.button_up(symbol, modifiers)

    def on_update(self, delta):
        if not self.paused:
            self.controller.update(delta)
            space.update(delta)

    def on_draw_before_ui(self):
        """Render the screen."""
        if focus := self.controller.ship:
            self.camera.position = Vec2(focus.center_x, focus.center_y)
        self.star_camera.position = self.camera.position * self.star_perspective      

        space.draw()

