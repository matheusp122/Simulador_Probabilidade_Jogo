import random

print("=== SIMULADOR DE DADOS ===")

aposta = input("Escolha par ou impar: ").lower()
quantidade_jogadas = int(input("Quantas rodadas deseja jogar? "))

acertos = 0

for rodada in range(1, quantidade_jogadas + 1):

    dado = random.randint(1, 6)

    if dado % 2 == 0:
        resultado = "par"
    else:
        resultado = "impar"

    print(f"Rodada {rodada}: saiu {dado} ({resultado})")

    if aposta == resultado:
        acertos += 1

print("\n=== RESULTADO FINAL ===")

print(f"Acertos: {acertos}")
print(f"Erros: {quantidade_jogadas - acertos}")

taxa = (acertos / quantidade_jogadas) * 100

print(f"Taxa de acertos: {taxa:.2f}%")
print("Probabilidade teórica: 50%")