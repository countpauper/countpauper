import sys 
from window import *
import arcade
from ship import *
from pathlib import Path
global window   # keep alive 

def main(args):
    print("A star 0.1")

    arcade.resources.add_resource_handle("ships", Path("assets/ships").resolve())

    player = Ship(Model())

    window = Window(width=512, title="A*")
    window.add_sprite(player.sprite)

    arcade.run() 

if __name__ == "__main__":
    main(sys.argv)
