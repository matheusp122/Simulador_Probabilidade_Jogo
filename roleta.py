import random

simbolos = ["🍒","🍉","🍏","💥","❌"]

pontuacao = {
    "🍒":30,
    "🍉":45,
    "🍏":50,
    "💥":70,
    "❌":0
}

ganho = 0

while True:
    print("-=-=-=-=Bem-vindo à roleta!-=-=-=-=-=-")
    input("\033[1;31mPressione ENTER para girar a roleta\033[0m")

    roleta = []
    
    for i in range(3):
        sequencia = random.choice(simbolos)
        roleta.append(sequencia)
    print("-=-=-=-=-=-=-=-=-=-")    
    print(f"\033[1;31m{roleta}\033[0m")

    if roleta[0] == roleta[1] == roleta[2]:
        pontos = pontuacao[roleta[0]] * 1.5
    
    elif roleta[0] == roleta[1]:
        pontos = pontuacao[roleta[0]]
    
    elif roleta[0] == roleta[2]:
        pontos = pontuacao[roleta[0]]
    
    elif roleta[1] == roleta[2]:
        pontos = pontuacao[roleta[1]]

    else:
        pontos = 0

    ganho += int(pontos)

    print("-=-=-=-=-=-=-=-=-=-")
    print(f"\033[1;32mVocê ganhou {int(pontos)} pontos!\033[0m")
    print(f"\033[1;33mTotal de pontos: {ganho}\033[0m")

    continuar = input("\033[1;33mDeseja continuar jogando? (s/n): \033[0m")
    if continuar.lower() != "s":
        break