# Constantes de validação e critérios de aprovação
NOTA_MIN = 0.0
NOTA_MAX = 10.0
MEDIA_APROVACAO = 7.0
MEDIA_REPROVACAO = 4.0


def _valida(nota, numero):
    """Garante que a nota esteja no intervalo permitido (0.0 a 10.0)."""
    if not (NOTA_MIN <= nota <= NOTA_MAX):
        raise ValueError(f"Nota {numero} fora do intervalo: {nota}")


def calcula_media(n1, n2, n3):
    """
    Calcula a média ponderada das três notas.
    Pesos: n1 = 1, n2 = 1, n3 = 2
    Fórmula: (n1 + n2 + 2 * n3) / 4
    """
    for i, n in enumerate((n1, n2, n3), 1):
        _valida(n, i)
    return (n1 + n2 + 2 * n3) / 4


def situacao(media):
    """Retorna 'aprovado', 'recuperacao' ou 'reprovado' baseada na média."""
    if media >= MEDIA_APROVACAO:
        return "aprovado"
    elif media >= MEDIA_REPROVACAO:
        return "recuperacao"
    else:
        return "reprovado"