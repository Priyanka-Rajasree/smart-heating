from occupants import is_home, too_cold
import pytest

def test_is_home_occupants():
    assert is_home(23) == True
    assert is_home(0) == True
    assert is_home(14) == False

# too_cold(temp, hour):
def test_too_cold_room():
    assert too_cold(18, 23) == True
    assert too_cold(15, 0) == True 
    assert too_cold(15, 14) == False
    assert too_cold(15, 23) == True
    assert too_cold(25, 0) == False 
    assert too_cold(25, 14) == False
    assert too_cold(25, 23) == False 
    assert too_cold(19, 0) == False 
    assert too_cold(19, 23) == False
    assert too_cold(19, 14) == False
