import sys 
from window import StarWindow
from space import space
import arcade
from control import Control
global window   # keep alive 
from stars import Stars
from ship import Ship
from model import Model
import argparse

def parse_arguments():
    parser = argparse.ArgumentParser(
                    prog='A star 0.2',
                    description='A modern take on Asteroids')
    parser.add_argument('--width', type=int, help="Window width in pixels. If given windowed mode is enabled")      
    parser.add_argument('--height', type=int, help="Window height in pixels. By default the same as width.")
    args =  parser.parse_args()
    if hasattr(args, "help"):
        parser.print_help()
        sys.exit(0)
    return args

def main(args):
    args = parse_arguments()

    player = Ship(Model())
    window = StarWindow(width=args.width, height=args.height or args.width, title="A*")
    space.add(player)
    space.add(Stars(10000, 10000.0))
    space.spawn_asteroids(300)    
    window.control(Control(player))

    arcade.run() 

if __name__ == "__main__":
    main(sys.argv)
