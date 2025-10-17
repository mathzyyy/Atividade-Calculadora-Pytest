from calculadora import Calculadora
import pytest

calc = Calculadora()

def test_soma():
    assert calc.soma(2, 4) == 6
    assert calc.soma(3, 6) == 9
    assert calc.soma(5, 9) == 14

def test_subtracao():
    assert calc.subtracao(3, 5) == -2
    assert calc.subtracao(9, 6) == 3
    assert calc.subtracao(0, 4) == -4

def test_multiplicacao():
    assert calc.multiplicacao(2, 3) == 6
    assert calc.multiplicacao(9, 5) == 45
    assert calc.multiplicacao(3, 4) == 12

def test_divisao():
    assert calc.divisao(6, 3) == 2
    assert calc.divisao(10, 2) == 5
    assert calc.divisao(-9, 3) == -3

def test_divisao_por_zero():
    with pytest.raises(ValueError, match="Divisão por zero não permitida."):
        calc.divisao(10, 0)

def test_potenciacao():
    assert calc.potenciacao(2, 3) == 8
    assert calc.potenciacao(4, 5) == 1024
    assert calc.potenciacao(3, 5) == 243

def test_raiz_quadrada():
    assert calc.raiz_quadrada(9) == 3
    assert calc.raiz_quadrada(16) == 4
    assert calc.raiz_quadrada(4) == 2

def test_raiz_quadrada_negativa():
    with pytest.raises(ValueError, match="Raiz Quadrada por valor negativo não permitida."):
        calc.raiz_quadrada(-16)

def test_media():
    assert calc.media([2, 3, 6, 5]) == 4
    assert calc.media([2, 4, 6, 8]) == 5
    assert pytest.approx(calc.media([1.5, 2.5, 3.5]), 0.1) == 2.5

def test_media_lista_vazia():
    with pytest.raises(ValueError, match="A lista não pode estar vazia."):
        calc.media([])

def test_modulo():
    assert calc.modulo(-10) == 10
    assert calc.modulo(7) == 7
    assert calc.modulo(0) == 0

def test_percentual():
    assert calc.percentual(25, 100) == 25.0
    assert calc.percentual(1, 4) == 25.0
    assert calc.percentual(0, 10) == 0.0

def test_percentual_erro():
    with pytest.raises(ValueError, match="Total não pode ser zero."):
        calc.percentual(10, 0)
