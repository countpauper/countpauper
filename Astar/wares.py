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

def find_weapon_design(name, designs):
    return ([d for d in designs if d.name==name] + [None])[0]

def load_ship_model(attributes, weapon_designs):
    if weapon:=attributes.get('weapon', 'railgun'):
        attributes['weapon'] = find_weapon_design(weapon, weapon_designs)
    return Model(**attributes)

def load_ship_models(resource, weapon_designs):
    path = arcade_resouces.resolve(resource)
    with open(path) as f:
        weapon_data = json.load(f)
    
    return [load_ship_model(attributes, weapon_designs) for attributes in weapon_data]

def load_wares(model_path, design_path):
    wares=dict()
    designs = load_weapon_designs(design_path)
    wares['primary']= [design for design in designs if design.slots==[1]]
    wares['double'] = [design for design in designs if design.slots==[0,1]]
    wares['secondary']= [design for design in designs if 2 in design.slots]
    wares['tertiary']= [design for design in designs if 3 in design.slots]

    models = load_ship_models(model_path, designs)
    wares['ships'] = models
    
    wares['supplies']=[ Repair(5000), Restock(35), Life() ]

    return wares