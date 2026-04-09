import triangle
import pytest

def test_values_incorrects():
    assert triangle.type_triangle(-1,5,5) == 0
    assert triangle.type_triangle(0,0,0) == 0
    assert triangle.type_triangle(0,5,5) == 0
    
def test_equilatero():
    assert triangle.type_triangle(5,5,5) == 1

def test_escaleno():
    assert triangle.type_triangle(5,6,2) == 2

def test_isosceles():
    assert triangle.type_triangle(5,6,6) == 2
    