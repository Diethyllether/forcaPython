import random

def verificar(chute,palavra):
    if not chute == palavra:
        return False;
    else:
        return True;

# def dica(palavra,chutes):
#     p = list(palavra)
#     r = random.randint(0,chutes-1)
#     for c in range(0, r):
#         print(p[c],end=" ")
