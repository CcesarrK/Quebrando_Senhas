# Imports de outros "files" do arquivo
from Combinacoes import Gerar_combinacoes
from Gerar_hash import gerar_hash

def Quebrar_senhas(usuarios, palavras):

    encontrados = {} #cria uma variavel e abre ela em um dicionario

#cria uma variavel, abre ela em uma dicionario, dentro dele cada usuario e senha são separados, é extraído o conteudo linha por linha e colocados no item "usuarios" que devolve pro dicionario "Hash_para_usuarios"
    hash_para_usuarios = { hash_senha: usuario for usuario, hash_senha in usuarios.items()} 

    total_testes = 0 #conta quantos testes teve para que futuramente consiga ser mostrado no codigo

    for tentativa in Gerar_combinacoes(palavras): #abre um 'for' para contar quantos testes foram feitos
        total_testes += 1 #soma +1 em cada loop

        if total_testes % 50000 == 0: #se o resultado matematico do total de testes for igual a 0
            print(f"Testadas {total_testes} combinações...") #o codígo executa um "print" exibindo quantas combiaçoes foram feitas

        h = gerar_hash(tentativa) #importa "gerar_hash" de outro 'file' e coloca ele em uma variavel chamada "h"

        if h in hash_para_usuarios: #usa um block 'if' para comparar os hashs criados
            usuario = hash_para_usuarios[h] 

            if usuario not in encontrados:#se ele não achar nada
                encontrados[usuario] = tentativa #o programa coloca em tentativas

    return encontrados #depois, retorna todos que foram encontrados