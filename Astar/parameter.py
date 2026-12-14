
import random 
from star_math import lerp
from collections.abc import Sequence
from itertools import accumulate 

class Param[T]:
    """A fixed parameter value"""
    def __init__(self, v: T):
        self.value = v

    def __call__(self) -> T:
        return self.value 

class ParamUniform:
    """A random parmeter from a uniformly distributed floating point range"""
    def __init__(self, begin:float, end:float):
        self.begin = begin
        self.end = end

    def __call__(self) -> float:
        return random.uniform(self.begin, self.end)

class ParamLerp[T]:
    """A random interpolated value or iterable between a and b"""
    def __init__(self, a:T, b:T):
        self.a=a
        self.b=b

    def __call__(self) -> T:
        return lerp(random.uniform(0.0, 1.0), self.a, self.b)
    
        
class ParamGauss:
    """A parameter generated in a gaussian distribution with average mu and stddev sigma"""
    def __init__(self, mu:float, sigma:float):
        self.mu = mu
        self.sigma = sigma

    def __call__(self) -> float:
        return random.gauss(self.mu, self.sigma)

class ParamChoice[T]:
    """A random parameter generator option selected from a collection or range()"""
    def __init__(self, options: Sequence[T]):
        self.options = options
        
    def __call__(self) -> T:
        return random.choice(self.options)

class ParamPopulation[T]:
    """A weighted random selection from a number of (chance, result) tuples arguments
    chances are normalized over the total, so they can be fractions, percentages or any other scale.
    Population items with chance 0 are not considered. If no population with chance>0 is available the result is always None""" 
    def __init__(self, *table: tuple[float, T]):
        self.population = [option for chance,option in table if chance>0]
        if not self.population:
            raise ValueError("Population is too small to chose from")
        self.cum_weights = list(accumulate([chance for chance,_ in table if chance>0]))
            
    def __call__(self) -> T:
        return random.choices(self.population, cum_weights=self.cum_weights, k=1)[0]

    
type RandomFloat = Param[float] | ParamUniform | ParamGauss | ParamChoice[float] | ParamPopulation[float] | ParamLerp[float]
type RandomInt = Param[int] | ParamChoice[int] | ParamPopulation[int]
type RandomStr = Param[str] | ParamChoice[str] | ParamPopulation[str]
type RandomAny = Param | ParamUniform | ParamGauss | ParamChoice | ParamLerp | ParamPopulation
