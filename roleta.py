
import random
import time

simbolos = ["🍒", "🍉", "🍏", "💥", "❌"]

pontuacao = {
    "🍒": 30,
    "🍉": 45,
    "🍏": 50,
    "💥": 70,
    "❌": 0
}

ganho = 0

while True:
    print("========= BEM-VINDO À ROLETA! ==========")
    input("\033[1;34mPressione ENTER para girar a roleta\033[0m")

    roleta = []

    for i in range(3):
        sequencia = random.choice(simbolos)
        roleta.append(sequencia)

    print("\n\033[1;31m=== ROLETA ===\033[0m")

    for j in range(20):

        simbolos_rolando = []

        for i in range(3):
            sequencia = random.choice(simbolos)
            simbolos_rolando.append(sequencia)

        print("\033[2K", end="\r")
        print(" | ".join(simbolos_rolando), end="", flush=True)


        time.sleep(0.08 + j * 0.02)

    print("\033[2K", end="\r")
    print(" | ".join(roleta))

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

    ganho += pontos

    print(f"\n\033[1;32mVocê ganhou {pontos:g} pontos!\033[0m")
    print(f"\n\033[1;34mTotal de pontos: {ganho:g}\033[0m")

    continuar = input(
        "\033[1;33mDeseja continuar jogando? (s/n): \033[0m"
    )

    if continuar.lower() != "s":

        break