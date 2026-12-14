import random

numeros = random.sample(range(1, 100), 5)#sample retorna uma lista de números, onde sua quantidade é definida dentro do parênteses
print(f"Os valores sorteados são: {sorted(numeros)}")

tupla = tuple(numeros)
maior = max(tupla)
menor = min(tupla)

print(f"O maior valor é {maior}")
print(f"O menor valor é {menor}")


