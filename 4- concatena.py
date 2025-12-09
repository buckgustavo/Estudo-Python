name = input("Digite o nome do filme:\n")
yearLaunche = int(input("Digite o ano de lançamento do filme:\n"))
noteMovie = float(input("Digite a nota do filme:\n"))
print("Dados do Filme")
print("====================")

# Alternativa 01 - Concatenação

# print("nome do filme: ",name)
# print("ano de lançamento: ",yearLaunche)
# print("nota do filme: ",noteMovie)

# Alternativa 02 

#print("nome do filme: ",name,"\nano de lançamento: ",yearLaunche,"\nnota do filme: ",noteMovie)

# Alternativa 03 - f-string
print(f"nome do filme: {name}\n"
      f"ano de lançamento: {yearLaunche}\n"
      f"nota do filme: {noteMovie}"
      )

#f-string melhor
