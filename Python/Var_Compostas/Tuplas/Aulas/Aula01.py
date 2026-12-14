# tupla = ("pizza", "hamburger", "batata", "suco")
# print(tupla[:2]) #do inicio ao elemento 2

# tuple(1) = "arroz" #tupla imutável
# print(tupla)


# #utilizando laço de repetição
# for lanche in tupla:
#     print(lanche) #mostra os valores

# for cont in range(len(tupla)):
#     print(cont) #mostra indices

# for position, comida in enumerate(tupla): #enumerate - nos dá o indície e os valores
#     print(position, comida)

# print(sorted(tupla)) #ordena a tupla, muda para lista e exibe 
# print(tupla)

a = (1, 3, 5, 7, 9)
b = (0, 2, 4, 6, 8)

c = a + b
print(sorted(c))

#.count - exibe quantas vezes um valor aparece
print(c.count(1))

#.index - exibe qual a posição do valor
print(c.index(7)) #se coloco um número na frente ex: (1, 7) ele exibe a partir da posição 1 quantos 7 existem na tupla 

#del apaga a variável ex: del(tupla) - apaga toda a tupla