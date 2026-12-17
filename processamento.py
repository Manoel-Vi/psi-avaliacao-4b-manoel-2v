
def validar_grupo(texto):
    """Recebe texto. Devolve (tamanho, None) ou (None, mensagem)."""
    qtd = texto.strip()
    if qtd == "":
        print("Campo Vazio, informe uma quantidade.")
        return (None, "Campo Vazio, informe uma quantidade.")
    try:
        tamanho = int(qtd)
        if tamanho < 1 or tamanho > 8:
            print("Informe uma quantidade de 1 á 8.")
            return (None, "Informe uma quantidade no intervalo de 1 á 8.")
        return (tamanho, None)
    except ValueError:
        print("Campo não é um número, informe uma quantidade válida.")
        return (None, "Campo não é um número inteiro, informe uma quantidade válida.")


def filtrar_oficinas(oficinas, tamanho):
    """Recebe uma lista e um inteiro válido. Devolve uma lista de oficinas."""
    lista_disponiveis = []
    try:
        for oficina in oficinas:
            if oficina["aberta"]:
                if oficina["vagas"] >= tamanho:
                    lista_disponiveis.append(oficina)
        return lista_disponiveis 
    except ValueError:
        return lista_disponiveis
    


# 4. Explique uma decisão. Complete os comentários abaixo.
# Trecho que decide a inclusão:
#for oficina in oficinas:
#   if oficina["aberta"]:
#Cinema não entra pois sua variavel do dicionario oficina["aberta"] é false

# Robótica e Cinema para um grupo de 4 pessoas:
# Se precisasse sobrar uma vaga após acomodar o grupo (regra e resultado):
# Trocaria a parte do if - if oficina["vagas"] >= tamanho: para if oficina["vagas"] > tamanho:, porque ai, ia procurar a oficina que está com o tamanho menor do que as vagas da oficina, e agora no resultado iria aparecer as oficinas de fotografia e cinema
