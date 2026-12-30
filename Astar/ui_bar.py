from arcade import gui
from arcade.types import Color
from star_math import lerp
from pyglet.math import clamp

class HorizontalBar(gui.UIAnchorLayout):
    def __init__(self, width, height, full_color=(255,255,255,255), empty_color=None):
        super().__init__(width=width, height=height, size_hint=None)
        self.bar = gui.UISpace(width=width, height=height -2, size_hint=None)
        self.full_color = full_color 
        self.empty_color = empty_color or full_color 
        self.bar.with_background(color=full_color)
        self.add(self.bar, anchor_x="left", anchor_y="center")

    def set_fraction(self, fraction):
        fraction = clamp(fraction, 0.0, 1.0)
        width = int(self.width * fraction)
        if width<=0:
            self.bar.visible = False
        else:
            self.bar.width = width  
            rgb = (int(c) for c in lerp(fraction, self.empty_color, self.full_color))
            self.bar.with_background(color=Color(*rgb))
            self.bar.visible = True
    
