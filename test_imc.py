import pytest
from calculoIMC import calculo_imc, class_imc

def test_calculo_para_validar_imc():
    assert calculo_imc(1.80, 80) == pytest.approx(24.69, abs=0.02)

def test_return_resultado_imc_Obesidade3():
    assert class_imc(40.0) == "Obesidade grau 3"

def test_return_resultado_imc_Obesidade2():
    assert class_imc(37.0) == "Obesidade grau 2"

def test_return_resultado_imc_Obesidade1():
    assert class_imc(31.0) == "Obesidade grau 1"

def test_return_resultado_imc_SobrePeso():
    assert class_imc(28.0) == "Sobre peso"

def test_return_resultado_imc_pesonormal():
    assert class_imc(20.0) == "Peso normal"

def test_return_resultado_imc_Abaixo():
    assert class_imc(17.0) == "Abaixo do Peso"

def test_return_resultado_imc_Invalido():
    assert class_imc(-40.0) == "Peso ou altura Invalidos"
