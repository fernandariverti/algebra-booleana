import itertools

proposicao = input("Digite a proposição: ")

variaveis = []

for letra in proposicao:
    if letra.isalpha() and letra.isupper():
        if letra not in variaveis:
            variaveis.append(letra)

print("Variáveis:", variaveis)

combinacoes = list(itertools.product([0, 1], repeat=len(variaveis)))
print(combinacoes)

def avaliar(expressao, variaveis, valores):
    expr = expressao

    for var, val in zip(variaveis, valores):
        expr = expr.replace(var, str(val))

    return eval(expr)

print(variaveis, "| resultado")

for valores in combinacoes:
    resultado = avaliar(proposicao, variaveis, valores)
    print(valores, "|", int(resultado))




    