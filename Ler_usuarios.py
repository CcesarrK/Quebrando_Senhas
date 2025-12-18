#Função focada em ler os usuarios do .txt
def Ler_usuarios(arquivo): #define a função

    usuarios = {} #define a variavel "usuario" como um dicionario

    with open(arquivo, "r") as f: #abre o arquivo no modo "read" e define a variavel com o nome 'f'


#bloco que lê cada linha e separa cada informação pelo ":"
        for linha in f: 
            linha = linha.strip()

            if ":" in linha:
                usuario, hash_senha = linha.split(":")
                usuarios[usuario] = hash_senha

    return usuarios #devovle toda a informação coletada