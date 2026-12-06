from arcade import Window, SpriteList, csscolor


class Window(Window):
    """
    Main application class.
    """

    def __init__(self, **kwargs):
        # Call the parent class to set up the window
        width = kwargs.get('width', 500)
        super().__init__(width, 
                         kwargs.get('height', width),
                        kwargs.get('title','game'))
        self.background_color = kwargs.get('bg',csscolor.BLACK)
        self.sprites=SpriteList()


    def on_draw(self):
        """Render the screen."""

        self.clear()
        self.sprites.draw()

    def add_sprite(self, sprite):
        self.sprites.append(sprite)