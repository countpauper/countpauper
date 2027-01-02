import math

class Rater:
    """Rate limiter calls a callback at a frequency"""

    def __init__(self, rate, callback, delay=0.0):
        self.rate = rate 
        self.cooldown = delay
        self.callback = callback

    def update(self, delta, *args, **kwargs):
        self.cooldown -= delta
        while self.cooldown<=0:
            self.callback(*args, **kwargs)
            self.cooldown += 1.0 / self.rate if self.rate else math.inf
 