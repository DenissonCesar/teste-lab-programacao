from questao04 import lista

def tres_maiores(numeros: list[int]):
    ordem = sorted(numeros, reverse=True)
    return ordem[:3]

print(tres_maiores(lista))