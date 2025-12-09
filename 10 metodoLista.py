filmList = ["Star Wars", "inception", "interstellar", "tenet", "the dark knight"]

# 1 Tamanho da lista
print(len(filmList))

# 2 Recuperar um item da lista
print(filmList.index("tenet"))  

# Adicionar um item ao final da lista
filmList.append("Duna")
print(filmList)

# 4 Ordenar a lista
filmList.sort()
print(filmList)

# Copiar filmes de uma lista para outra
newFilmList = filmList.copy()
newFilmList.remove("Duna")
print(newFilmList)

# 6 Remover todos os itens da lista
filmList.clear()
print(filmList)





 

