import sys 
from window import *
import arcade
from ship import *
from asteroid import *
from control import Control
from pathlib import Path
global window   # keep alive 
from stars import Stars
from pyglet.math import Vec2
import random

def main(args):
    print("A star 0.1")

    arcade.resources.add_resource_handle("ships", Path("assets/ships").resolve())
    arcade.resources.add_resource_handle("projectiles", Path("assets/projectiles").resolve())

    Asteroid.load_resources(Path("assets/asteroids"))

    player = Ship(Model())
    window = Window(width=512, title="A*")
    window.add(player)
    window.add(Stars(10000, 10000.0))
    for _ in range(100):
        window.add(Asteroid(range(-1000,1000), range(-1000, 1000)))
    window.control(Control(player))

    arcade.run() 

if __name__ == "__main__":
    main(sys.argv)
