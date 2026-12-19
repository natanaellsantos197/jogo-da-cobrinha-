import random

"""

    Jogo da Cobrinha

    Este é um jogo simples da cobrinha implementado em Python usando a biblioteca Pygame.
    O objetivo do jogo é controlar a cobrinha para comer a comida que aparece na tela, 
    fazendo com que ela cresça. O jogo termina quando a cobrinha colide com as bordas da tela ou consigo mesma.

    para isso a cobrinha e representada por uma lista de segmentos, onde cada segmento e uma lista de tuplas representando 
    as coordenadas x e y de cada segmento da cobrinha. A comida e representada por uma tupla com as coordenadas x e y da comida.

    o espaco de jogo e representado por uma matriz de 20x20, onde cada celula da matriz representa um bloco do jogo.
    e as paredes do jogo sao representadas pelas bordas da tela, que sao desenhadas com uma cor diferente do fundo do jogo.
    vou usar o conceito de colisão para detectar quando a cobrinha colide com a comida ou com as paredes do jogo.
    parte principal do jogo, onde a cobrinha e controlada pelo jogador e a comida e gerada aleatoriamente na tela.

    essa e parte logica do jogo, depois vou usar a biblioteca Pygame para desenhar a cobrinha, a comida e as paredes do jogo na tela, 
    e para capturar os eventos de teclado do jogador.
    vai ter 4 paredes, em cima em baixo e nas laterais, e a cobrinha nao pode atravessar essas paredes, 
    caso isso aconteca o jogo termina.

    Bom vamos la! e que deus seja misericordioso com nosso codigo e que ele funcione sem erros, amem! 
"""

cobrinha = [(10, 10)] 
novo_pedaco_da_cobrinha = (10, 10) 
cabeca_da_cobrinha = cobrinha[0]
comida = (random.randint(0, 19), random.randint(0, 19))
direcao = (0, 0)
matriz = [[0 for x in range(20)] for y in range(20)]

        
   


