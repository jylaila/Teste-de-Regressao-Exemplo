def calcular_desconto(valor_compra):
    if valor_compra >= 100:
        return valor_compra * 0.9
    return valor_compra

def frete_gratis(valor_compra):
    """Retorna True se a compra tiver frete grátis."""
    return valor_compra >= 200