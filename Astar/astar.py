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

    Ship.load_resources(Path("assets/ships"), Path("assets/projectiles"))
    Asteroid.load_resources(Path("assets/asteroids"))

    player = Ship(Model())
    window = Window(width=512, title="A*")
    space.add(player)
    space.add(Stars(10000, 10000.0))
    while space.mass() < 100000000000:
        space.add(Asteroid(range(-1000,1000), range(-1000, 1000)))
    window.control(Control(player))

    arcade.run() 

if __name__ == "__main__":
    main(sys.argv)
