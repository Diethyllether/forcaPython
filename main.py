from colorama import Fore, Style
from unidecode import unidecode
import palavras as p
import jogo_forca as j

print("Forca")

PALAVRA = unidecode(p.aleatorio())
P = list(PALAVRA)
c = 0
while c <= 6:
    if c == 0:
        print("""
 ________
/        \\
|
|
|
|
|
|___________""")
        print(f"{P[c]}\n")
    elif c == 1:
        print("""
 ________
/        \\
|        0
|
|
|
|
|___________""")
        print(f"{P[c]}\n")
    elif c == 2:
        print("""
 ________
/        \\
|        0
|        |
|
|
|
|___________""")
        print(f"{P[c]}\n")
    elif c == 3:
        print("""
 ________
/        \\
|        0
|        |\\
|
|
|
|___________""")
        print(f"{P[c]}\n")
    elif c == 4:
        print("""
 ________
/        \\
|        0
|       /|\\
|
|
|
|___________""")
        print(f"{P[c]}\n")
    elif c == 5:
        print("""
 ________
/        \\
|        0
|       /|\\
|       /
|
|
|___________""")
        print(f"{P[c]}\n")

    else:
        print("""
 ________
/        \\
|        0
|       /|\\
|       / \\
|
|
|___________""")
        print(Fore.RED + "Perdeu!" + Style.RESET_ALL)
    chute = unidecode(input("qual a palavra: "))
    if not j.verificar(chute, PALAVRA):
        c += 1
        print(Fore.RED + "Errou!" + Style.RESET_ALL)
    else:
        print(Fore.GREEN + "Acertou!" + Style.RESET_ALL)
        break
