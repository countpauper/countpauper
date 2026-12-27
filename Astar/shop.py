from arcade import gui
from arcade.gui import events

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


class ShopButton(gui.UIFlatButton):
    
    def on_event(self, event):
        if (not self.visible and 
            (isinstance(event, events.UIControllerEvent) or 
            isinstance(event, events.UIMouseEvent) or 
            isinstance(event, events.UIKeyEvent))):
            return False
        return super().on_event(event)

class BuyButton(ShopButton):
    def __init__(self, ware, player, **kwargs):
        super(BuyButton, self).__init__(
                text=f"₵",
                font_size=16,
                style=gui.UIFlatButton.STYLE_BLUE,
                **kwargs)
        self.event("on_click")(lambda event, ware=ware, player=player: self._buy(ware, player))
        self.event("on_update")(lambda dt, ware=ware, player=player: self._update_button(ware, player))
        self._update_button(ware, player)

    def _buy(self, ware, player):
        player.credits -= player.ship().upgrade_price(ware)
        ware.award(player.ship(), 1)

    def _update_button(self, ware, player):
        if player.ship().has(ware):
            self.visible = False 
        else:
            self.visible = True
            if player.ship().compatible(ware):
                price = player.ship().upgrade_price(ware)
                self.text = f"₵{price}"
                self.disabled = price > player.credits
            else:
                self.text = "Incompatible"
                self.disabled = True
            self.visible = True 
        if mng:=self.get_ui_manager():
            mng.execute_layout()

class SellButton(ShopButton):
    def __init__(self, ware, player, **kwargs):
        super(SellButton, self).__init__(
                text=f"Sell ₵",
                font_size=16,
                style=gui.UIFlatButton.DEFAULT_STYLE,
                **kwargs)
        self.event("on_click")(lambda event, ware=ware, player=player: self._sell(ware, player))
        self.event("on_update")(lambda dt, ware=ware, player=player: self._update_button(ware, player))
        self._update_button(ware, player)

    def _sell(self, ware, player):
        sale=player.ship().has(ware)
        for item in sale:
            player.credits += item.sell_price()
            player.ship().remove(item)

    def _update_button(self,item, player):
        if sale:=player.ship().has(item):
            self.visible = True 
            sell_price = sum(obj.sell_price() for obj in sale)
            if sell_price > 0:
                self.text = f"Sell ₵{sell_price}"
                self.disabled = False
            else:
                self.text = f"Full"
                self.disabled = True
        else:
            self.visible = False
        if mng:=self.get_ui_manager():
            mng.execute_layout()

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
        for row, ware in enumerate(wares):
            graphic= gui.UILabel(
                text="graphic",
                font_size=16,
                align="center"
            )
            item_lbl = gui.UILabel(
                text=ware.name.title(),
                font_size=16,
                align="right"
            )
            desc_lbl = gui.UILabel(
                text=ware.description,
                font_size=12,
                align="left",
                multiline=True
            )

            button_layout = gui.UIAnchorLayout(width=120, height=20, align='left')
            buy_btn = BuyButton(ware, player)
            sell_btn = SellButton(ware, player)
            
            grid.add(graphic, column=0, row=row)
            grid.add(item_lbl, column=1, row=row)
            grid.add(desc_lbl, column=2, row=row)
            grid.add(button_layout, column=3, row=row)
            button_layout.add(buy_btn)  
            button_layout.add(sell_btn)  

        self.add(child=grid)
    
    def title(self):
        return self.heading.text
     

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
