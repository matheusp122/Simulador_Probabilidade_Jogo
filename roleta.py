import random
import time

def jogar_roleta():
        
    simbolos = ["🍒", "🍉", "🍏", "💥", "❌"]

    pontuacao = {
        "🍒": 30,
        "🍉": 45,
        "🍏": 50,
        "💥": 70,
        "❌": 0
    }

    ganho = 0

    print("========= BEM-VINDO À ROLETA! ==========")

    while True:
        input("\nPressione ENTER para girar a roleta")

        roleta = []

        for i in range(3):
            sequencia = random.choice(simbolos)
            roleta.append(sequencia)

        print("\n=== ROLETA ===")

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

        print(f"\nVocê ganhou {pontos} pontos!")
        print(f"Total de pontos: {ganho}")

        continuar = input("\nDeseja continuar jogando? (s/n): ")

        if continuar.lower() != "s":

            break