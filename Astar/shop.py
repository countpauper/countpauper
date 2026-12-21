from loot import *
from weapon import Design
from model import Model 
from arcade import gui

class StatusBar(gui.UIBoxLayout):
    def __init__(self, ship):
        super().__init__(vertical=False, space_between=12)
        self.ship = ship
        self.credits = gui.UILabel(text="₵0000000", font_size=20, bold=True)
        self.add(child=self.credits)
        self.credits.event("on_update")(self.update)

    def update(self, dt):
        self.credits.text = f"₵{self.ship.credits:07d}"

class Menu(gui.UIBoxLayout):
    def __init__(self, shop):
        super().__init__(vertical=False, space_between=6)
        for idx, section in enumerate(("Primary", "Secondary", "Ships", "Supplies")):
            button = gui.UIFlatButton(text=section, width=104, height=48)
            button.event("on_click")(
                lambda event, selected=idx: shop._select_section(selected)
            )
            self.add(child=button)

        exit_button = gui.UIFlatButton(
            text="Exit",
            width=104,
            height=48,
            style=gui.UIFlatButton.STYLE_RED,
        )
        exit_button.event("on_click")(shop._exit_to_game)
        self.add(child=exit_button)


wares = dict(
    primary=[
        Design("railgun",   slot=0, ammo="dart",   rate=1.5, speed=1000, mass=150, heat=100, price=10000),
        Design("gatling",   slot=0, ammo="bullet", rate=5.0, speed=500, mass=20, price=12000),
        Design("cannon",    slot=0, ammo="bullet", rate=2.0, speed=500, mass=50, heat=500, explosion=10, price=15000),
        Design("laser",     slot=0, ammo="beam",  rate=1.0, heat=1000, price=25000)
    ],
    secondary=[
        Design("rocket launcher", slot=2, ammo="rocket",  rate=1.0, speed=200, life=2.5,  mass= 50,  heat=1000,  explosion=20, price=15000),
        Design("mine bay",        slot=2, ammo="mine",    rate=2.0, speed=0,   life=10.0, mass=200,  heat=5000,  agility=1.0, explosion=50, price=20000),
        Design("missile rack",    slot=2, ammo="missile", rate=0.5, charge=0.5, speed=300, life=5.0,  mass=100,  heat=2000,  agility=3.0, explosion=25, price=30000),
        Design("torpedo tube",    slot=2, ammo="torpedo", rate=0.3, charge=0.5, speed=100, life=3.5,  mass=300,  heat=10000, agility=2.0, explosion=100, price=28000)
    ],
    ## todo: double primary for heavily armed ships (in stead off, hide incompatible slots of model) 
    ## if 2nd mount is None: single, else double 
    ## TODO turret slot
    ship=[
        Model("scout", acceleration=150, maneuverability=1.0, rotation=540, armor=4000, toughness=6, 
              mounts=[(20,0), None, None, None], price=30000)
    ],
    supplies=[
        Repair(5000),
        Restock(35),
        Life()
    ],
)

class Section(gui.UIBoxLayout):
    def __init__(self, title, wares, ship):
        super().__init__(vertical=True, align="center", space_between=16)
        self.visible = False
        self.heading = gui.UILabel(
            text=title,
            font_size=28,
            bold=True,
            align="center"
        )
        self.add(child=self.heading)
        columns = 4 

        grid = gui.UIGridLayout(
            column_count=columns,
            row_count=len(wares),
            horizontal_spacing=12,
            vertical_spacing=12,
            size_hint=(0.96, 0.94))
        for row, item in enumerate(wares):
            graphic= gui.UILabel(
                text="graphic",
                font_size=16,
                align="center"
            )
            item_lbl = gui.UILabel(
                text=item.name.title(),
                font_size=16,
                align="right"
            )
            desc_lbl = gui.UILabel(
                text=item.description,
                font_size=12,
                align="left",
                multiline=True
            )

            buy_btn = gui.UIFlatButton(
                text=f"₵{item.price()}",
                font_size=16,
                style=gui.UIFlatButton.STYLE_BLUE,
            )
            buy_btn.event("on_update")(lambda event, button=buy_btn, item=item, ship=ship: self._update_buy_btn(button, item, ship))
            buy_btn.event("on_click")(lambda event, item=item, ship=ship: self._buy(item, ship))
            grid.add(graphic, column=0, row=row)
            grid.add(item_lbl, column=1, row=row)
            grid.add(desc_lbl, column=2, row=row)  
            grid.add(buy_btn, column=3, row=row)  

        self.add(child=grid)

    def _update_buy_btn(self, button, item, ship):
        button.disabled = item.price() > ship.credits

    def _buy(self, item, ship):
        ship.credits -= item.price()
        item.award(ship, 1)

class Shop(gui.UIView):
    def __init__(self, ship):
        super().__init__()
        self.anchor = self.ui.add(gui.UIAnchorLayout())
        columns = [(1.0, None)]
        rows = [(0.1, None), (0.8,320), (0.1,None)]
        self.grid = self.anchor.add(
            gui.UIGridLayout(
                column_count=len(columns),
                row_count=len(rows),
                horizontal_spacing=8,
                vertical_spacing=8,
                size_hint=(0.96, 0.94),
            ),
            anchor_x="center",
            anchor_y="center",
        )

        cells = {}
        for row_idx, (row_hint, row_min) in enumerate(rows):
            for col_idx, (col_hint, col_min) in enumerate(columns):
                cell = gui.UIAnchorLayout(
                    size_hint=(col_hint, row_hint),
                    size_hint_min=(col_min, row_min)
                )
                self.grid.add(cell, column=col_idx, row=row_idx)
                cell.add(
                    gui.UISpace(size_hint=(1, 1), color=(14, 20, 32, 235)),
                    anchor_x="center",
                    anchor_y="center",
                )
                cells[(row_idx, col_idx)] = cell

        self.status_bar = StatusBar(ship)
        cells[(0, 0)].add(
            self.status_bar,
            anchor_x="center",
            anchor_y="center",
        )

        self.sections = [
            Section(name, items, ship) for name, items in wares.items()
        ]

        self.sections[0].visible = True
        for section in self.sections:
            cells[(1, 0)].add(
                section,
                anchor_x="center",
                anchor_y="center",
            )

        menu = Menu(self)
        cells[(2, 0)].add(
            menu,
            anchor_x="center",
            anchor_y="center",
        )

    def _select_section(self, selected):
        for section in self.sections:
            section.visible = False 
        self.sections[selected].visible = True

    def _exit_to_game(self, event):
        self.window.show_view(self.window.views["hud"])
        self.window.paused = False

    def on_show_view(self):
        super().on_show_view()
        self.window.set_exclusive_mouse(exclusive=False)
