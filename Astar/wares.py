from loot import *
from weapon import Design
from model import Model 
from arcade import resources as arcade_resouces
import json 

def load_weapon_designs(resource):
    path = arcade_resouces.resolve(resource)
    with open(path) as f:
        weapon_data = json.load(f)
    return [Design(**attributes) for attributes in weapon_data]        

def load_ship_models(resource):
    path = arcade_resouces.resolve(resource)
    with open(path) as f:
        weapon_data = json.load(f)
    return [Model(**attributes) for attributes in weapon_data]

def load_wares(model_path, design_path):
    wares=dict()
    designs = load_weapon_designs(design_path)
    wares['primary']= [design for design in designs if design.slot==1]
    wares['double']= [design for design in designs if design.slot==[0,1]]
    wares['secondary']= [design for design in designs if design.slot==2]
    wares['tertiary']= [design for design in designs if design.slot==3]

    models = load_ship_models(model_path)
    wares['ships'] = models
    
    wares['supplies']=[ Repair(5000), Restock(35), Life() ]

    return wares