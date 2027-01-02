from sys import exit
from arcade import run, resources as arcade_resources
from pathlib import Path
from field import FieldOverlay

# For resource loading 
from particles import Particles
from ammunition import Ammunition 
from composition import Composition 
from explosion import Explosion 
from model import Model

from window import StarWindow
from space import Space
from control import Control
global window   # keep alive 
from stars import Stars
from ship import Ship
from wares import load_wares 
import argparse


def parse_arguments():
    parser = argparse.ArgumentParser(
                    prog='A star 0.2',
                    description='A modern take on Asteroids')
    parser.add_argument('--width', type=int, help="Window width in pixels. If given windowed mode is enabled")      
    parser.add_argument('--height', type=int, help="Window height in pixels. By default the same as width.")
    parser.add_argument('--debug', type=str, help=argparse.SUPPRESS)
    args =  parser.parse_args()
    if hasattr(args, "help"):
        parser.print_help()
        exit(0)
    return args
    
def load_resources(resource_path="resources"):
    arcade_resources.add_resource_handle("textures", Path(f"{resource_path}/textures").resolve())
    arcade_resources.add_resource_handle("sounds", Path(f"{resource_path}/sounds").resolve())
    arcade_resources.add_resource_handle("data", Path(f"{resource_path}/data").resolve())

    Particles.load_resources()
    Ammunition.load_resources()
    Composition.load_resources()
    Explosion.load_resources()
    Model.load_resources()
    Particles.load_resources()



def main():
    args = parse_arguments()
    load_resources()
    wares = load_wares(":data:ship_models.json", ":data:weapon_designs.json")
    player = Control()    
    debug_options = args.debug.split(",") if args.debug else []
    Model.default = wares['ships'][0]
    space = Space()
    ship = Ship(space, Model.default,pilot=player)
    if "field" in debug_options:
        space.add(FieldOverlay(ship))

    player.subscribe(ship)
    space.add(ship)
    space.add(Stars(10000, 100000.0))
    space.spawn_asteroids()
    space.spawn_pirates(wares)

    window = StarWindow(width=args.width, height=args.height or args.width, title="A*", game=space, player=player)
    window.add_shop(player, wares)

    window.control(player)

    run() 
    return 0

if __name__ == "__main__":
    exit(main())
