import random

recordes = {}
jogar = "s"

while jogar == "s":
    print("\n===== JOGO DE ADIVINHAÇÃO =====")

    # 1. Escolher o intervalo (repete até digitar algo válido)
    intervalo = 0
    while intervalo < 2:
        texto = input("Escolha o limite do intervalo: ")
        if texto.isdigit():
            intervalo = int(texto)
            if intervalo < 2:
                print("Digite um número maior que 1!")
        else:
            print("Digite um número inteiro válido!")

    # 2. Dificuldade e limite de tentativas
    modo = input("Ativar modo difícil? (s/n): ").lower()

    if intervalo == 10:
        limite = 3
    else:
        limite = 0
        capacidade = 1
        while capacidade < intervalo + 1:
            capacidade = capacidade * 2
            limite += 1

    # 3. Preparar a partida
    numero_secreto = random.randint(1, intervalo)
    tentativas = 0
    chave = str(intervalo) + modo

    print("\nAdivinhe um número de 1 a", intervalo)
    if modo == "s":
        print("Limite de tentativas:", limite)
    else:
        print("Tentativas ilimitadas!")

    # 4. Rodar a partida
    while True:
        texto = input("\nDigite seu palpite: ")

        if not texto.isdigit():
            print("Digite um número inteiro válido!")
            continue

        palpite = int(texto)

        if palpite < 1 or palpite > intervalo:
            print("Número fora do intervalo!")
            continue

        tentativas += 1

        if palpite == numero_secreto:
            print("Parabéns! Você acertou!")
            if chave not in recordes or tentativas < recordes[chave]:
                recordes[chave] = tentativas
                print("Novo recorde!")
            break
        elif palpite < numero_secreto:
            print("O número secreto é maior!")
        else:
            print("O número secreto é menor!")

        if modo == "s" and tentativas >= limite:
            print("Você perdeu! O número secreto era:", numero_secreto)
            break

        if modo == "s":
            print("Tentativas restantes:", limite - tentativas)

    # 5. Resultado e nova partida
    print("\n===== RESULTADO =====")
    print("Total de tentativas:", tentativas)

    if chave in recordes:
        print("Recorde:", recordes[chave], "tentativa(s)")
    else:
        print("Nenhum recorde registrado.")

    jogar = input("\nJogar novamente? (s/n): ").lower()

print("Obrigado por jogar!")