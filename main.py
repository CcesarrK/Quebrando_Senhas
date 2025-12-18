# Área dos imports
from Ler_palavras import Ler_palavras
from Ler_usuarios import Ler_usuarios
from QuebraSenha import Quebrar_senhas
from SalvaSenhas_Desconhecidas import Salvar_desconhecidas
from SalvaSenhas_quebradas import salva_quebradas
import time
import os


def main(): #define a função

    print("Lendo arquvios...")
    time.sleep(2) #segura o codigo nesse linha pelo tempo dentro dos "()"


#define os .txt em duas variaveis
    usuarios = Ler_usuarios("usuarios_senhascodificadas.txt")
    palavras = Ler_palavras("wordlist.txt")


    os.system("cls || clear") #limpa tudo acima dessa linha
    print(f"{len(usuarios)} Usuarios carregados.")
    print(f"{len(palavras)} Palavras carregadas.")
    time.sleep(1)


    print("iniciando hackeamento irado!😎😎")
    time.sleep(2)
    os.system("cls || clear")
    encontradas = Quebrar_senhas(usuarios, palavras) #define a variavel "encontradas" com as informações do QuebraSenha


#salvando os resultados usando funções pre-programadas
    print("salvando resultados...")
    salva_quebradas(encontradas) 
    Salvar_desconhecidas(usuarios, encontradas)
    os.system("cls || clear")


#finalizando com uma pequena decoração
    print()
    print(f"{len(encontradas)} senha(s) encontrada(s).")
    time.sleep(1)
    print(f"{len(usuarios) - len(encontradas)} senha(s) não encontrada(s).")
    time.sleep(1)
    print()
    print("Arquivos criados:")
    print(" - Senhas_Descobertas")
    print(" - Senhas_Desconhecidas")


#linha de codigo que te obriga a executar apenas o arquivo main
if __name__ == "__main__":
    main()