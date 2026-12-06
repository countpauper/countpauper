import sys 
from window import *
import arcade
from ship import *
from control import Control
from pathlib import Path
global window   # keep alive 
from stars import Stars


def main(args):
    print("A star 0.1")

    arcade.resources.add_resource_handle("ships", Path("assets/ships").resolve())
    arcade.resources.add_resource_handle("projectiles", Path("assets/projectiles").resolve())

    player = Ship(Model())

    window = Window(width=512, title="A*")
    stars = Stars(10000, 10000.0)
    window.add(player)
    window.add(stars)
    window.control(Control(player))

    arcade.run() 

if __name__ == "__main__":
    main(sys.argv)
