from rolar_dados import jogar_dados
from roleta_brasileira import jogar_roleta_brasileira
from roleta import jogar_roleta

print("====ESCOLHA A OPÇÃO DE APOSTA====")
print("1 - 🎲 Jogue o dado")
print("2 - 🎰 Gire a roleta")
print("3 - ⚪ Roleta brasileira")
print("0 - para sair do programa")
print("=" * 33)

modo_jogo = int(input("Escolha a opção de aposta que quer jogar: "))

while modo_jogo not in (1, 2, 3):
    print("Opção inválida. Por favor, escolha 1, 2 ou 3.")
    modo_jogo = int(input("Escolha a opção de aposta que quer jogar: "))

if modo_jogo == 1:
    jogar_dados()
elif modo_jogo == 2:
    jogar_roleta()
elif modo_jogo == 3:
    jogar_roleta_brasileira()
else:
    print("Opção inválida, escolha entre 1, 2 e 3")    