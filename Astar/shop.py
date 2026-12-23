
from arcade import gui

class StatusBar(gui.UIBoxLayout):
    def __init__(self, player):
        super().__init__(vertical=False, space_between=12)
        self.player = player
        self.credits = gui.UILabel(text="₵0000000", font_size=20, bold=True)
        self.add(child=self.credits)
        self.credits.event("on_update")(self.update)

    def update(self, dt):
        self.credits.text = f"₵{self.player.credits:07d}"

class Menu(gui.UIBoxLayout):
    def __init__(self, shop):
        super().__init__(vertical=False, space_between=6)
        for section in shop.sections:
            button = gui.UIFlatButton(text=section.title(), width=104, height=48)
            button.event("on_click")(
                lambda event, _section=section: shop._select_section(_section)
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
    def __init__(self, title, wares, player):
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
                text=f"₵",
                font_size=16,
                style=gui.UIFlatButton.STYLE_BLUE,
            )
            self._update_buy_btn(buy_btn, item, player)
            buy_btn.event("on_update")(lambda event, button=buy_btn, item=item, player=player: self._update_buy_btn(button, item, player))
            buy_btn.event("on_click")(lambda event, item=item, player=player: self._buy(item, player))
            grid.add(graphic, column=0, row=row)
            grid.add(item_lbl, column=1, row=row)
            grid.add(desc_lbl, column=2, row=row)  
            grid.add(buy_btn, column=3, row=row)  

        self.add(child=grid)

    def title(self):
        return self.heading.text
     
    def _update_buy_btn(self, button, item, player):
        if sale:=player.ship().has(item):
            sell_price = sum(obj.sell_price() for obj in sale)
            if sell_price>0:
                button.text=f"Sell ₵{sell_price}"
                button.enabled = True
            else:
                button.text=f"Full"
                button.disabled = True
        elif player.ship().compatible(item):
            button.text=f"₵{item.price()}"
            button.disabled = item.price() > player.credits
        else:
            button.text="Incompatible"
            button.disabled = True

    def _buy(self, item, player):
        player.credits -= item.price()
        item.award(player.ship(), 1)

class Shop(gui.UIView):
    def __init__(self, player, wares):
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

        self.status_bar = StatusBar(player)
        cells[(0, 0)].add(
            self.status_bar,
            anchor_x="center",
            anchor_y="center",
        )

        self.sections = [
            Section(name, items, player) for name, items in wares.items() if items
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
        selected.visible = True

    def _exit_to_game(self, event):
        self.window.show_view(self.window.views["hud"])
        self.window.paused = False

    def on_show_view(self):
        super().on_show_view()
        self.window.set_exclusive_mouse(exclusive=False)
