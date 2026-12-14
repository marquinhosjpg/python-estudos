lista = []
for number in range(5):
    lista.append(int(input(f"Digite um valor para a posição {number+1}: ")))

print(f'Você digitou os valores {", ".join(map(str, lista))}')

maior = max(lista)
menor = min(lista)

max_position = []
min_position = []

for chave, valor in enumerate(lista): #troquei para enumerate
    if valor == maior: #trocando >= por ==
        max_position.append(chave+1)

print(f'O maior valor digitado foi {maior} nas posições {", ".join(map(str, max_position))}')

for chave, valor in enumerate(lista): 
    if valor == menor: #trocando >= por ==
        min_position.append(chave+1)

print(f'O menor valor digitado foi {menor} nas posições {", ".join(map(str, min_position))}')

#tentar fazer uma função depois para facilitar e não ter repetição