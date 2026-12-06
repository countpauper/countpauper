from arcade import Window, SpriteList, csscolor, Camera2D, types
from control import Dummy
from pyglet.math import Vec2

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
        self.drawlist=[]
        self.updatelist=[]
        self.focus = None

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

    def on_mouse_press(self, x, y, button, modifiers):
        self.controller.button_down(button, modifiers)

    def on_mouse_release(self, x, y, button, modifiers):
        self.controller.button_up(button, modifiers)

    def on_key_press(self, symbol, modifiers):
        self.controller.button_down(symbol, modifiers)

    def on_key_release(self, symbol, modifiers):
        self.controller.button_up(symbol, modifiers)

    def on_update(self, delta):
        for object in self.updatelist:
            object.update(delta)
        self.controller.update(delta)

        for sprite in self.sprites:
            # sprite.update(delta_time=delta) this is dumb and uses velocity as per update frame ... 
            dp = sprite.velocity * delta
            sprite.center_x += dp.x
            sprite.center_y += dp.y

    def on_draw(self):
        """Render the screen."""

        self.clear()
        if self.focus:
            self.camera.position = Vec2(self.focus.center_x, self.focus.center_y)

        self.camera.use()
        for obj in self.drawlist:
            obj.draw()
        self.sprites.draw()

    def add(self, object):
        if hasattr(object, "sprite"):
            self.sprites.append(object.sprite)
            if self.focus is None:
                self.focus = object.sprite # first one added is the focus   
        if hasattr(object, "draw"):
            self.drawlist.append(object)
        if hasattr( object, "update"):
            self.updatelist.append(object)
