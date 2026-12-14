import math 

class Credits:
    def __init__(self, credits_per_kg):
        self.credits_per_kg = credits_per_kg

    def award(self, player, kg):
        credits = int(self.credits_per_kg * kg)
        earned = player.pay(credits)
        return f"₵{earned}"  

class Repair:
    def __init__(self, hitpoints):
        self.hitpoints = hitpoints
      
    def award(self, player, kg):
        repaired = player.repair(self.hitpoints)
        return "❤" * int(math.ceil(repaired / 1000))
