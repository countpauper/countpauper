from arcade import gui, color, get_window
from ui_bar import HorizontalBar

class HUD(gui.UIView):
    def __init__(self, ship, **kwargs):
        super().__init__()
        self.ship = ship
        self.credits = gui.UILabel(text="₵0000000")
        self.speedometer = gui.UILabel(text="000000 m/s")
        self.health_bar = HorizontalBar(200, 16, color.GREEN, color.RED)
        self.anchor = self.ui.add(gui.UIAnchorLayout())
        self.top_box = self.anchor.add(
            anchor_x="left",
            anchor_y="top",            
            child=gui.UIBoxLayout(vertical=False, space_between=3)
        )
        self.top_box.add(
            child=self.credits
        )
        self.top_box.add(        
            child=self.health_bar
        )
        self.top_box.add(
            child=self.speedometer
        )
    
    def on_show_view(self):
        get_window().set_exclusive_mouse(exclusive=True)

    def on_draw_before_ui(self):
        self.window.on_draw_before_ui()

        self.credits.text = f"₵{self.ship.credits:07d}"
        self.speedometer.text = f"{int(self.ship.velocity.length()):05d} m/s"
        self.health_bar.set_fraction(self.ship.hitpoints / self.ship.model.armor)