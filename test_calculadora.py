from calculadora import calcula_media, situacao
import pytest

def test_media_simples():
    """Média ponderada: (n1 + n2 + 2*n3) / 4"""
    n1, n2, n3 = 8.0, 7.0, 9.0
    resultado = calcula_media(n1, n2, n3)
    assert resultado == pytest.approx(8.25)  # tolerância 1e-6

def test_aluno_aprovado():
    """media >= 7.0"""
    assert situacao(7.0)  == "aprovado"
    assert situacao(8.5)  == "aprovado"
    assert situacao(10.0) == "aprovado"

def test_aluno_em_recuperacao():
    """4.0 <= media < 7.0"""
    assert situacao(4.0)  == "recuperacao"
    assert situacao(6.9)  == "recuperacao"
    assert situacao(6.99) == "recuperacao"  # fronteira superior

def test_aluno_reprovado():
    """media < 4.0"""
    assert situacao(3.9)  == "reprovado"
    assert situacao(0.0)  == "reprovado"
    assert situacao(3.99) == "reprovado"    # fronteira inferior

def test_nota_acima_de_10_e_invalida():
    with pytest.raises(ValueError):
        calcula_media(11.0, 7.0, 8.0)

def test_nota_negativa_e_invalida():
    with pytest.raises(ValueError):
        calcula_media(7.0, -1.0, 8.0)

def test_notas_nos_limites_validos():
    """0.0 e 10.0 são limites válidos — não devem lançar erro"""
    assert calcula_media(0.0,  0.0,  0.0)  == pytest.approx(0.0)
    assert calcula_media(10.0, 10.0, 10.0) == pytest.approx(10.0)
