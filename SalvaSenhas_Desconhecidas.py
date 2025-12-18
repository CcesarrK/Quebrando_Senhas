def Salvar_desconhecidas(usuarios, encontrados): #define a função para salvar as senhas desconhecidas

    with open("Senhas_Desconhecidas", "w") as f: #abre/cria o arquivo "Senhas_Desconhecidas" com a função 'w' de write (cria ou sobreescreve no arquivo) com o nome de f

        for usuario in sorted(usuarios.keys()): #pega apenas os as keys "usuarios"

            if usuario not in encontrados: #se não achar o "usuario" em "encontrados"

                f.write(f"{usuario}:{usuarios[usuario]}\n") #ele escreve o usuario que ele não descobriu e a key no arquivo "Senhas_Desconhecidas"