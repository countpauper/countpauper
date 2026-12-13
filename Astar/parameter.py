
import random 
from star_math import lerp
from collections.abc import Sequence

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

type RandomFloat = Param[float] | ParamUniform | ParamGauss | ParamChoice[float] | ParamLerp[float]
type RandomInt = Param[int] | ParamChoice[int] 
type RandomStr = Param[str] | ParamChoice[str]
type RandomAny = Param | ParamUniform | ParamGauss | ParamChoice | ParamLerp
