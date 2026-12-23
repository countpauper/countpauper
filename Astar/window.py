from arcade import Window, set_background_color, csscolor, Camera2D, types, gui
from control import Dummy, Control
from hud import HUD
from pyglet.math import Vec2, clamp
from space import space
from shop import Shop
from star_math import sigmoid
from asteroid import Asteroid

class StarWindow(Window):
    """
    Main application class.
    """
    def __init__(self, player, **kwargs):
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
            hud=HUD(player.ship())
            # TODO menu 
        )        
        self.show_view(self.views['hud'])
        self.paused = False 

        self.focus = None
        self.camera = Camera2D(
            projection=types.LBWH(-width//2, -height//2, width, height),
            position=(0, 0)
        )
        self.star_camera = Camera2D(
            projection=types.LBWH(-width//2, -height//2, width, height),
            position = (0,0)
        )
        self.set_zoom( width / 1000.0)
        # self.star_perspective = 0.2

        self.camera.use()        
        self.controller = Dummy()

    def control(self, controller):
        self.controller = controller
        self.focus = controller.ship()
        self.controller.subscribe(self)

    def add_shop(self, ship, wares):
        self.views['shop'] = Shop(ship, wares)
    
    def on_mouse_motion(self, x, y, dx, dy):
        """ Handle Mouse Motion """
        self.controller.vertical(dy)
        self.controller.horizontal(dx)

    def on_mouse_scroll(self, x, y, dx, dy):
        self.controller.scroll_horizontal(dx)
        self.controller.scroll_vertical(dy)

    def on_mouse_press(self, x, y, button, modifiers):
        self.controller.button_down(button, modifiers)

    def on_mouse_release(self, x, y, button, modifiers):
        self.controller.button_up(button, modifiers)

    def on_key_press(self, symbol, modifiers):
        self.controller.button_down(symbol, modifiers)

    def on_key_release(self, symbol, modifiers):
        self.controller.button_up(symbol, modifiers)

    def trigger(self, fn):
        pass

    def joy(self, fn, force, delta):
        if fn==Control.FUNCTION_SCROLL_VERTICAL:
            self.set_zoom(self.camera.zoom * 1.0 + sigmoid(force, 10))
            return True 
        else:
            return False

    def set_zoom(self, zoom):
        min_zoom = Vec2(self.width, self.height).length() / (Asteroid.spawn_radius[0] - Asteroid.max_radius) # Asteroid spawn radius
        zoom = clamp(zoom, min_zoom, 3.0)
        self.camera.zoom = zoom
        self.star_camera.zoom = self.camera.zoom * 0.2

    def release(self, fn):
        if fn == Control.FUNCTION_SHOP: 
            self.show_view(self.views['shop'])
            self.paused = True
            return True 
        elif fn == Control.FUNCTION_MENU:
            self.close()    # for now just quit
            return True 
        else:
            return True

    def on_update(self, delta):
        if not self.paused:
            self.controller.update(delta)
            space.update(delta)

    def on_draw_before_ui(self):
        """Render the screen."""
        if self.focus:
            self.camera.position = Vec2(self.focus.center_x, self.focus.center_y)
        self.star_camera.position = self.camera.position

        space.draw()

