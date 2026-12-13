from arcade import gui, color
from ui_bar import HorizontalBar

class HUD(gui.UIView):
    def __init__(self, **kwargs):
        super().__init__()
        self.credits = gui.UILabel(text="₵0000000")
        self.health_bar = HorizontalBar(200, 16, color.GREEN, color.RED)
        self.anchor = self.ui.add(gui.UIAnchorLayout())
        self.top_box = self.anchor.add(
            anchor_x="left",
            anchor_y="top",            
            child=gui.UIBoxLayout(vertical=False)
        )

        self.top_box.add(
            child=self.credits
        )
        self.top_box.add(        
            child=self.health_bar
        )
        self.top_box.add(
            child=gui.UILabel(text="test")
        )
    def on_show_view(self):
        super().on_show_view()

    def on_draw_before_ui(self):
        self.window.on_draw_before_ui()

        # TODO split to update function or make something more like an MVP 
        ship = self.window.controller.ship
        self.credits.text = f"₵{ship.credits:07d}"
        self.health_bar.set_fraction(ship.hitpoints / ship.model.armor)