print("====ESCOLHA A OPÇÃO DE APOSTA====")
print("1 - 🎲 Jogue o dado")
print("2 - 🎰 Gire a roleta")
print("3 - Roleta brasileira")
print("=" * 33)

while True:
    try:
        modo_jogo = int(input("Escolha a opção de aposta que quer jogar: "))
        if modo_jogo in (1, 2):
            break
        print("Opção inválida. Escolha 1 ou 2.")
    except ValueError:
        print("==ESCOLHA A OPÇÃO DE APOSTA==")
        print("1 - 🎲 Jogue o dado")
        print("2 - 🎰 Gire a roleta")
        print("=" * 29)
        print("\033[91mEntrada inválida. Por favor, digite um número.\033[0m")