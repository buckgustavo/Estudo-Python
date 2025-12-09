filmsSet = {"The Shawshank Redemption", "The Godfather", "The Dark Knight", "Pulp Fiction"}
print(type(filmsSet))

# 1 Buscar o tamanho do set
print(len(filmsSet))

# 2 True e 1 são considerados o mesmo valor 
exampleSet = {"The Godfather", True, 1, 3.5}
print(exampleSet)

# 3 Adicionar um item de outro set
filmsSet.update(exampleSet)
print(filmsSet)

# 4 remover um item do set  
filmsSet.remove(True)
filmsSet.remove(3.5)
print(filmsSet)


    