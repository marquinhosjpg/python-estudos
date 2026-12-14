import random

aleatorio = list(random.sample(range(1, 100), 5))

#o remove retira o 1º número encontrado caso tenha mais de uma aparição do mesmo número

#enumerate pega tanto a chave quanto o valor

for chave, valor in enumerate(aleatorio):
    print(f"Chave: {chave:<5} Valor: {valor}")

print("Cheguei ao fim da lista!")