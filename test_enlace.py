import pytest
from enlace import perdidas_totales, potencia_recibida, margen


def test_perdidas_solo_fibra():
    assert perdidas_totales(100, 0.2, n_conectores=0) == pytest.approx(20)


def test_potencia_recibida():
    assert potencia_recibida(0, 100, 0.2, n_conectores=0) == pytest.approx(-20)


def test_margen():
    assert margen(-20, -28) == pytest.approx(8)
