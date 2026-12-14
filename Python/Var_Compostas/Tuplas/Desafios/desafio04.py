lista = []

for number in range(4):
    lista.append(int(input("Digite um valor: ")))

print(f"Você digitou os valores: {tuple(lista)}")

if 9 in lista:
    print(f"O número 09 apareceu {lista.count(9)} vezes!")
else:
    print("O número 09 não foi inserido!")

if 3 in lista:
    print(f"O número 03 está na {lista.index(3)+1}º posição" )
else:
    print("O número 03 não foi inserido!")

par = []
for value in lista:
    if value %2 == 0:
        par.append(value)

if par:
    print(f"Os números pares inseridos foram: {par}")
else:
    print("Sem números pares")

#Verificar try/except e if para o "1 vezes"