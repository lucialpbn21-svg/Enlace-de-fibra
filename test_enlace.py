import pytest
from enlace import perdidas_totales, potencia_recibida, margen, distancia-maxima


def test_perdidas_solo_fibra():
    assert perdidas_totales(100, 0.2, n_conectores=0) == pytest.approx(20)


def test_potencia_recibida():
    assert potencia_recibida(0, 100, 0.2, n_conectores=0) == pytest.approx(-20)


def test_margen():
    assert margen(-20, -28) == pytest.approx(8)


def test_distancia_maxima():
    assert distancia_maxima(0, -28, 0.2, n_conectores=0) == pytest.approx(140)
