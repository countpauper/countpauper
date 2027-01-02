from rater import Rater
from unittest.mock import Mock

def test_rater_at_1Hz():
    callback = Mock()
    rater = Rater(1.0, callback)
    rater.update(0.0) 
    assert callback.call_count==1
    rater.update(0.5)
    assert callback.call_count==1
    rater.update(0.5)
    assert callback.call_count==2
    rater.update(2.0)
    assert callback.call_count==4

def test_rater_at_0Hz():
    callback = Mock()
    rater = Rater(0.0, callback)
    rater.update(0.0) 
    assert callback.call_count==1
    rater.update(1e12)
    assert callback.call_count==1

def test_rater_at_with_delay():
    callback = Mock()
    rater = Rater(1.0, callback, delay=0.1)
    rater.update(0.0) 
    assert callback.call_count==0
    rater.update(0.1)
    assert callback.call_count==1
    rater.update(0.9)
    assert callback.call_count==1
    rater.update(0.1)
    assert callback.call_count==2

def test_rater_called_with_arguments():
    callback = Mock()
    rater = Rater(1.0, callback)
    rater.update(0.0, 1, test='two')
    callback.assert_called_with(1, test='two')
    rater.update(1.0, 3)
    callback.assert_called_with(3)

