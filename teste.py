import random

simbolos = ["❤","🎁","😢"]

pontuacao = {
    "❤": 50,
    "🎁": 25,
    "😢": 0
}

ganho = 0

roleta = []

for i in range(3):
    sequencia = random.choice(simbolos)
    roleta.append(sequencia)

print(roleta)

if roleta[0] == roleta[1] == roleta[2]:
    pontos = pontuacao[roleta[0]] * 1.67

elif roleta[0] == roleta[1]:
    pontos = pontuacao[roleta[0]]

elif roleta[0] == roleta[2]:
    ponto = pontuacao[roleta[0]]

elif roleta[1] == roleta[2]:
    ponto = pontuacao[roleta[1]]

ganho += int(pontos)

print(f"\nVocê ganhou {ponto}pontos!")
print(f"\nTotal de pontos: {ganho}")