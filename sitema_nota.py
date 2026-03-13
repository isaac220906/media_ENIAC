exercicios = [0] * 8
sprint = [0] * 3
pesos = [0.1, 0.2, 0.7]


def mensagem(nota):
    if nota >= 6:
        print("\nParabéns, você passou na matéria!\n")
    else:
        print("\nInfelizmente você ficou de DP, boa sorte na próxima.\n")


def prova():
    soma = 0
    # o try/expect é um tratamento de erro
    for i in range(8):
        while True:
            try:
                exercicios[i] = float(input(f"Digite o exercício {i+1}: "))
                soma += exercicios[i]
                break
            except ValueError:
                print("⚠ Entrada inválida! Digite um número válido.\n")

    mediaexerc = soma / 8
    print(f"\nSua média nos exercícios é: {round(mediaexerc, 2)}")
    # "f" puxa uma váriavel que precisa estar dentro de uma "{}"

    while True:
        try:
            prov = float(input("\nEscreva a nota da prova: "))
            break
        except ValueError:
            print("⚠ Digite um número válido.\n")

    while True:
        try:
            port = float(input("Escreva a nota do portfólio: "))
            break
        except ValueError:
            print("⚠ Digite um número válido.\n")

    med = (port * 0.3) + (prov * 0.5) + (mediaexerc * 0.2)
    med = round(med, 2)

    print(f"\nA sua média final é: {med}")
    mensagem(med)


def projeto():
    proj = 0

    for i in range(3):
        while True:
            try:
                sprint[i] = float(input(f"Digite a nota da sprint {i+1}: "))
                proj += sprint[i] * pesos[i]
                #serve para evitar repedir o codigo
                break
            except ValueError:
                print("⚠ Entrada inválida! Digite um número válido.\n")

    proj = round(proj, 2)
    print(f"\nA nota do seu projeto é: {proj}")

    mensagem(proj)


def inicio():
    print("Digite 1 para Projeto")
    print("Digite 2 para Prova")

    while True:
        try:
            opcao = int(input("Matéria escolhida: "))
            break
        except ValueError:
            print("⚠ Digite apenas 1 ou 2.\n")

    if opcao == 1:
        projeto()
    elif opcao == 2:
        prova()
    else:
        print("\nOpção inválida\n")
# "elif" aqui serve para rodar apenas a opcao selecionada

if __name__ == "__main__":
    inicio()