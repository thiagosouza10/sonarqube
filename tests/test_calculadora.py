import pytest
from app.calculadora import somar, subtrair, multiplicar, dividir

def test_somar():
    assert somar(2, 3) == 5

def test_subtrair():
    assert subtrair(5, 2) == 3

def test_multiplicar():
    assert multiplicar(4, 3) == 12

def test_dividir():
    assert dividir(10, 2) == 5.0

def test_dividir_por_zero():
    with pytest.raises(ValueError):
        dividir(10, 0)
