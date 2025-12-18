from itertools import product

def Gerar_combinacoes(palavras):
    
    for tamanho in range(1,6): #define um range de 1 ate 5 que utiliza a variavel "tamanho" como base de dados

        for comb in product(palavras, repeat = tamanho): #pega todas as palavras lidas no "wordlist" coloca todas em ordens aleatorias  

            yield " ".join(comb) #faz a separação de todas as palavras com um " " (um espaço)