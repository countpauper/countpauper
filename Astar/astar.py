import sys 
from window import *
import arcade
from control import Control
global window   # keep alive 
from stars import Stars
from ship import Ship
from model import Model

def main(args):
    print("A star 0.1")

    player = Ship(Model())
    window = Window(width=512, title="A*")
    space.add(player)
    space.add(Stars(10000, 10000.0))
    space.add_asteroids(100)    
    window.control(Control(player))

    arcade.run() 

if __name__ == "__main__":
    main(sys.argv)
