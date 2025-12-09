# 1 List valores de 0 a 10 q sejam menores q 4
listnumbers =[i for i in range(10) if i < 4]
print(listnumbers)

# Lista de filmes 
movielist = ["Titanic", "Titaball", "Avatar", "The Avengers", "Inception", "Interstellar"]

# 2 filmes q possuem a letra "e" no título 
movieswithE = [movie for movie in movielist if "E"in movie.lower()]
print(movieswithE)

# 3 filmes que eu assisti
movieswatched = [movie for movie in movielist if movie != "Avatar"]
print(movieswatched)

# 4 Encontrando um filme pelo nome
while True:
    searchname = input("Digite o nome do filme que deseja encontrar na lista (ou sair para encerrar):\n")
    if searchname.lower() == "sair":
        print("Encerrando a busca por filmes.")
        break

    foudmovies = [movie for movie in movielist if searchname.lower() in movie.lower()]
    if foudmovies:
        print(f" filme encontrado(s) com o nom: {searchname}:\n")
        for movie in foudmovies:
            print(movie)
    else:
        print("Nenhum filme encontrado com esse nome.")
