brasileirao = ("Flamengo", "Palmeiras", "Cruzeiro", "Fluminense", "Bahia", "Athlético Paranaense", "Santos", "Red Bull Bragatino", "Vasco", "Atlético Mineiro", "São Paulo", "Corinthians", "Coritiba", "Vitória", "Mirassol", "Grêmio", "Botafogo", "Internacional", "Remo", "Chapecoense")

p1 = brasileirao[:5]
print(f"Os primeiros 05 colocados são: {p1}")

p2 = brasileirao[-4:]
print(f"Os últimos 04 colocados são: {p2}")

p3 = sorted(brasileirao)
print(p3)

p4 = brasileirao.index("Chapecoense")
print(f"O time Chapecoense se encontra na {p4+1}º posição")