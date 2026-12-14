lista = ("zero", "um", "dois", "três", "quatro", "cinco", "seis", "sete", "oito", "nove", "dez")

while True:
    try:
        valor = int(input("Digite um número entre 0 e 10: "))    
        if 0 <= valor <= 10:
            print(f"O número digitado foi {lista[valor]}")
            break
        else:
            print("Digite um número válido!")
    except ValueError:
        print("Entrada inválida! Por favor, digite um número")

#Pesquisar try except else/continue e ver len(lista) como valor