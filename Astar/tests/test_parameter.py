from parameter import *
import types 

def test_fixed():
    assert Param(5)() == 5
    assert Param(-1.3)() == -1.3


def test_uniform():
    assert ParamUniform(0,1.0)() >= 0 
    assert ParamUniform(0,1.0)() <= 1.0 
    
def test_choice():
    assert ParamChoice(range(0,10))() in range(0,10)
    assert ParamChoice(("foo", "bar"))() in ("foo, bar")
    assert ParamChoice(["baz"])() is "baz"

def test_percentage():
    assert ParamPopulation((10, "foo"), (90,"bar"), (0,"baz"))() in ("foo", "bar")
    assert ParamPopulation()() is None 
    assert ParamPopulation((0,"fool"))() is None 
