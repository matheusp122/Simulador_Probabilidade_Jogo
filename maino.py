import random

print("-=" * 9)
print("SIMULADOR DE DADOS")
print("-=" * 9)

aposta = input("Faça sua aposta, escolha par ou ímpar: ").lower()
quantidade_jogadas = int(input("Digite a quantidade de jogadas que quer fazer: "))

acerto = 0

for rodada in range (1, quantidade_jogadas + 1):

    dado = random.randint(1, 6)

    if dado % 2 == 0:
        resultado = "par"
    else:
        resultado = "impar"

    print(f"Rodada: {rodada}: saiu {dado}, {resultado}")

    if aposta == resultado:
        acerto += 1
    
print("-=" * 9)
print(f"RESULTADO DA APOSTA")
print("-=" * 9)

print(f"Acertos: {acerto}")
print(f"erros: {quantidade_jogadas - acerto}")

taxa = (acerto / quantidade_jogadas) * 100

print(f"Taxa de acerto: {taxa:.2f}%")
print("Probabilidade teórica: 50%")