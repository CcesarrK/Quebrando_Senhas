#função para ler as palavras da wordlist
def Ler_palavras(arquivo): #define o nome da função

    with open(arquivo,"r") as f: #abre o arquivo no modo "read" e define a variavel com o nome 'f'

        return [linha.strip() for linha in f if linha.strip() != ""] #devolve cada palavra linha por linha  