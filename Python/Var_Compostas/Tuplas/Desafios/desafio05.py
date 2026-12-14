lista = ("Pão", 0.50, "Queijo", 0.75, "Mortadela", 0.40, "Suco", 1.75)

for position in range(0, len(lista), 2):
    item = lista[position]
    preco = lista[position + 1]
    print(f"{item:.<10} R${preco:.2f}")

#A sacada desse aqui é utilizar um range pulando a cada dois para formar pares

# item = lista[0::2] #a partir do 0 de 2 em 2
# valor = lista[1::2] #a partir do 1 de 2 em 2

# for i, v in zip(item, valor):
#     print(i, v)

#função zip é utilizada para combinar elementos de duas ou mais listas, tuplas ou outras sequências em pares ordenados.

#pesquisar mais sobre a função zip