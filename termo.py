import random
import unicodedata
from functions import banner, acertouLetraAmarelo, acertouLetraVerde


def normalizar(texto):
    return unicodedata.normalize("NFC", texto).casefold()

#teste

# Variavel para pegar as palavras na lista
with open("palavras.txt", "r", encoding="utf-8") as arquivo:
    palavras = [normalizar(linha.strip()) for linha in arquivo if linha.strip()]

banner() # Interface no terminal

# Loop para jogar novamente
while True:

    palavrasTentadas = {} # Dicionario para guardar os chutes
    dados = [] # Lista temporaria para mostrar na listagem de chutes

    # Escolhendo palavra para o jogo
    palavraSecreta1 = random.choice(palavras)
    tentativas = 6

    numeroTentativa = 1
    while numeroTentativa <= tentativas:
        # Pede a adivinhação
        chute = normalizar(input("\n").strip())

        # Verificando se tentativa é valida
        if len(chute) != len(palavraSecreta1):
            print("Tentativa invalida, digite uma palavra com 5 letras!")
            continue

        resultado = ""
        letrasRestantes = {}

        for i in range(len(palavraSecreta1)):
            if palavraSecreta1[i] != chute[i]:
                letrasRestantes[palavraSecreta1[i]] = letrasRestantes.get(palavraSecreta1[i], 0) + 1

        # Verificando cada letra por letra e comparando com a palavra secreta
        for i in range(len(palavraSecreta1)):

            # LETRA CORRETA NA POSICAO CORRETA = VERDE
            if chute[i] == palavraSecreta1[i]:
                resultado += acertouLetraVerde(chute[i])
            # LETRA ESTA NA PALAVRA (FORA DA POSICAO CORRETA) = AMARELA
            elif chute[i] in letrasRestantes and letrasRestantes[chute[i]] > 0:
                resultado += acertouLetraAmarelo(chute[i])
                letrasRestantes[chute[i]] -= 1
            else:
                resultado += chute[i]

        # Armazenando a palavra tentada e mostrando numa listagem
        palavrasTentadas[numeroTentativa] = {
            "palavra": chute,
            "resultado": resultado
        }

        print("\nPalavras tentadas:")
        for tentativa, dados in palavrasTentadas.items():
            print(f"{tentativa}ª: {dados['palavra']} -> {dados['resultado']}")

        # Loop
        numeroTentativa += 1

        if chute == palavraSecreta1:
            print("Parabens, voce acertou!!!")
            break
    else:
        print("Voce perdeu, muitas tentativas! A palavra certa era:\n", palavraSecreta1)

    resposta = input("\nJogar novamente? [S/N] ").strip().upper()

    if resposta != "S":
        print("Obrigado por jogar!")
        break