from room import step
import pytest

def test_heater_off_cools():
    assert step(20,10,False) == pytest.approx(19)

def test_heater_on_warms():
    assert step(20, 10, True) == pytest.approx(20.5)

