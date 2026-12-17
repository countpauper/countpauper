import math 

class Credits:
    def __init__(self, credits_per_kg):
        self.credits_per_kg = credits_per_kg
        self.name = "₵"
        self.description = "Credits"

    def price(self):
        return self.credits_per_kg * 1e9
    
    def award(self, player, kg):
        # TODO change kg to a size category in line with repair and restock bumps
        credits = int(self.credits_per_kg * kg)
        earned = player.pay(credits)
        return f"₵{earned}"  

class Repair:
    def __init__(self, hitpoints):
        self.hitpoints = hitpoints
        self.name = "Repair"
        self.description = "Ship hull integrity restored"

    def price(self):
        return self.hitpoints 
      
    def award(self, player, amt):
        repaired = player.repair(self.hitpoints * amt)
        return "❤" * int(math.ceil(repaired / 1000))

class Restock:
    def __init__(self, ammo):
        self.ammo = ammo 
        self.name = "Restock"
        self.description = "Ammunition is restocked"

    def price(self):
        return self.ammo * 100 

    def award(self, player, amt):
        # TODO increae ammo by ammo/amt
        return "Restock Ammo"

class Life:
    def __init__(self):
        self.name = "Life"
        self.description = "You gain one clone to restart after ship destruction"

    def price(self):
        return 25000

    def award(self, player, amt):
        # TODO increaes players' clones
        return "+ Life"


# TODO add bufs like mario, for a short time:
#    overdrive,
#    rapid fire, 
#    double credit 
#    drone (defense)
# Perhaps not in shop, just dropped, or if bought then active briefly after leaving the store  
# Loot should also drop from pirates 

