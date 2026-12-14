palavras = ("aprender", "programacao", "python", "computador", "banco", "dados", "teclado", "mouse", "internet", "algoritmo", "variavel", "tupla")
vogais = ["a", "e", "i", "o", "u"] #pode ser usado como 'aeiou' também


for palavra in palavras:
    novas_vogais = []
    for letra in palavra:
        if letra in vogais:
            novas_vogais.append(letra)

    print(f"Na palavra {palavra} temos as vogais {tuple(novas_vogais)}")    

#tratar caso haja palavras sem vogais, palavras com letras maiúsculas