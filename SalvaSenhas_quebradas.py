def salva_quebradas(encontrados): #funçao de senhas salvas

    organiza = sorted(encontrados.items(), key= lambda x: ( len(x[1].split()),x[1])) #cria uma variavel chamada "organiza" que junta todas as senhas quebradas 

    with open("Senhas_Descobertas", "w") as Descobertas: #abre/cria um arquivo chamado "Senhas_Descobertas" com a função 'w' de write (cria ou sobreescreve no arquivo) com o nome de "f"

        for usuario, senha in organiza: #para cada usuario e senha dentro do dicionario "organiza"

            Descobertas.write(f"{usuario}:{senha}\n") #coloca cada linha quebrada dentro do docoumento