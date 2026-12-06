Verde = "\033[32m"
Amarelo = "\033[33m"
Reset = "\033[0m"


def acertouLetraVerde(letra):
    return f"{Verde}{letra}{Reset}"


def acertouLetraAmarelo(letra):
    return f"{Amarelo}{letra}{Reset}"


def banner():
    art = """
#################################################
#                                               #
#                   JOGO TERMO                  #
#                                               #
#         Descubra a palavra secreta!           #
#                                               #
#                by Abbazzz                     #
#                                               #
#################################################
"""
    print(art)
    print("Digite palavras de 5 LETRAS, voce tem 6 TENTATIVAS!\n")
