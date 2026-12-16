from arcade import gui

class StatusBar(gui.UIBoxLayout):
    def __init__(self, ship):
        super().__init__(vertical=False, space_between=12)
        self.ship = ship
        self.credits = gui.UILabel(text="₵0000000", font_size=20, bold=True)
        self.add(child=self.credits)
        self.update()

    def update(self):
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

class Section(gui.UIBoxLayout):
    def __init__(self, title):
        super().__init__(vertical=True, align="center", space_between=16)
        self.visible = False
        self.heading = gui.UILabel(
            text=title,
            font_size=28,
            bold=True,
            align="center"
        )
        self.add(child=self.heading)
        self.add(
            child=gui.UILabel(
                text="Section content will appear here.",
                font_size=16,
                align="center",
            )
        )

class Shop(gui.UIView):
    def __init__(self, ship):
        super().__init__()
        self.anchor = self.ui.add(gui.UIAnchorLayout())
        self.grid = self.anchor.add(
            gui.UIGridLayout(
                column_count=3,
                row_count=3,
                horizontal_spacing=12,
                vertical_spacing=12,
                size_hint=(0.96, 0.94),
            ),
            anchor_x="center",
            anchor_y="center",
        )

        column_width = (0.2,0.6,0.2)
        row_height = (0.1, 0.8, 0.1)
        column_min_width = (None, 320, None)
        row_min_height = (24, None, None)
        cells = {}
        for row in range(3):
            for column in range(3):
                cell = gui.UIAnchorLayout(
                    size_hint=(column_width[column], row_height[row]),
                    size_hint_min=(column_min_width[column], row_min_height[row])
                )
                self.grid.add(cell, column=column, row=row)
                cell.add(
                    gui.UISpace(size_hint=(1, 1), color=(14, 20, 32, 235)),
                    anchor_x="center",
                    anchor_y="center",
                )
                cells[(row, column)] = cell

        self.status_bar = StatusBar(ship)
        cells[(0, 1)].add(
            self.status_bar,
            anchor_x="center",
            anchor_y="center",
        )

        cells[(1, 0)].add(
            gui.UILabel(
                text="SHOP",
                align="center"
            ),
            anchor_x="center",
            anchor_y="center",
        )
        cells[(1, 2)].add(
            gui.UILabel(
                text="CURRENT SHIP",
                align="center"
            ),
            anchor_x="center",
            anchor_y="center",
        )

        self.sections = [
            Section("Primary"),
            Section("Secondary"),
            Section("Ships"),
            Section("Supplies") ]
        
        self.sections[0].visible = True

        for section in self.sections:
            cells[(1, 1)].add(
                section,
                anchor_x="center",
                anchor_y="center",
            )

        menu = Menu(self)
        cells[(2, 1)].add(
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
        self.status_bar.update()
