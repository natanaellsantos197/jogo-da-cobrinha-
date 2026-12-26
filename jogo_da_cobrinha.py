import random

"""

    Jogo da Cobrinha

    Este é um jogo simples da cobrinha implementado em Python usando a biblioteca Pygame.
    O objetivo do jogo é controlar a cobrinha para comer a comida que aparece na tela, 
    fazendo com que ela cresça. O jogo termina quando a cobrinha colide com as bordas da tela ou consigo mesma.

    para isso a cobrinha e representada por uma lista de segmentos, onde cada segmento e uma lista de tuplas representando 
    as coordenadas x e y de cada segmento da cobrinha. A comida e representada por uma tupla com as coordenadas x e y da comida.

    o espaco de jogo e representado por uma matriz de 10x10, onde cada celula da matriz representa um bloco do jogo.
    e as paredes do jogo sao representadas pelas bordas da tela, que sao desenhadas com uma cor diferente do fundo do jogo.
    vou usar o conceito de colisão para detectar quando a cobrinha colide com a comida ou com as paredes do jogo.
    parte principal do jogo, onde a cobrinha e controlada pelo jogador e a comida e gerada aleatoriamente na tela.

    essa e parte logica do jogo, depois vou usar a biblioteca Pygame para desenhar a cobrinha, a comida e as paredes do jogo na tela, 
    e para capturar os eventos de teclado do jogador.
    vai ter 4 paredes, em cima em baixo e nas laterais, e a cobrinha nao pode atravessar essas paredes, 
    caso isso aconteca o jogo termina.

    Bom vamos la! e que deus seja misericordioso com nosso codigo e com migo e que ele funcione sem erros, amem! 
"""

coluna = 5
linha = 5
# aqui a cobra vai tar no inicio no meio da matriz de 10x10 (eu acho)
cobra = [(linha,coluna)]
direcao = "direita" # a direcao vai comeca na direita, para depois so calcular as direcoes
cabeca = cobra[0]
#contador para mostra no final  do jogo o tamanho da cobra 
tamanho_da_cobra = len(cobra)
comeu_comida = False


terreno = [
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", ".", ".", "."],
]

comida_linha = random.randrange(0,10)
comida_coluna = random.randrange(0,10)

def calcular_direcoes(direcao,cabeca):
    linha, coluna = cabeca

    if direcao == "cima":
        nova_direcao = (linha - 1, coluna)
        cabeca = nova_direcao
        return cabeca
    elif direcao == "baixo":
        nova_direcao = (linha + 1, coluna)
        cabeca = nova_direcao
        return cabeca
    elif direcao == "esquerda":
        nova_direcao = (linha, coluna -1 )
        cabeca = nova_direcao
        return cabeca
    elif direcao == "direita":
        nova_direcao = (linha, coluna +1)
        cabeca = nova_direcao
        return cabeca


print(calcular_direcoes("direita", (5, 5)))   # esperado: (5, 6)
print(calcular_direcoes("direita", (5, 6)))   # esperado: (5, 7)
print(calcular_direcoes("esquerda", (5, 5)))  # esperado: (5, 4)
