lista = []

while True:
    try:
        number = int(input("Digite um número: "))
        if number in lista:
            print("Valor duplicado! Não vou adicionar")
        else:
            lista.append(number)
            print("Valor adicionado com sucesso...")

        answer = input("Quer continuar? [S/N]: ").lower()
        if answer != "s":
            break

    except ValueError:
        print("Digite apenas números!")

lista.sort()

print(f'Você digitou os valores: {", ".join(map(str, lista))}')

#retirei a linha do 'quer continuar?' que repetir tanto no if quanto no else 
#tirei o validate = true e usei o break
#usei o try/except
#tentar mostrar quantas vezes o user tentou repetir
#mostrar quantos números foram add