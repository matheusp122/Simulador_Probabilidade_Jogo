import random

def jogar_roleta_brasileira():

    print("Bem-vindo a roleta brasileira, escolha um número de 1 a 36, e escolha também a cor vermelha ou preta")
    escolha_numero = int(input("Digite o número que quer apostar: "))
    escolha_cor = input("escolha a cor (vermelho) ou (preto): ").lower()

    aposta_numero = random.randint(1, 36)
    aposta_cor = random.choice(["vermelho", "preto"])

    print(f"O número sorteado foi {aposta_numero} e a cor foi {aposta_cor}")

    if escolha_numero == aposta_numero and escolha_cor == aposta_cor:
        print("Parabéns! Você acertou!")

    elif escolha_numero == aposta_numero:
        print("Você acertou o número, mas não a cor!")
    elif escolha_cor == aposta_cor:
        print("Você acertou a cor, mas não o número!")
        
    else:
        print("Não foi dessa vez, tente novamente!")