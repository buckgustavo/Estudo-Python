movieslist = ["Titanic", "Avatar", "The Avengers", "Inception", "Interstellar"]

# 1 interar valores de uma lista
for movie in movieslist:
    print(movie)

# 2 quando o requisito for atendido, saia do loop
for movie in movieslist:
    if movie == "Titanic":
     break
    print(movie)

# 3 quando o requisito for atendido, pule para o próximo item
for movie in movieslist:
    if movie == "Titanic":
     continue
    print(movie)

# 4 Avaliação do filme
moviename = input("Digite o nome do filme: ")
movierating = int(input("Digite quantas avaliações deseja fazer:\n "))

total = 0
for i in range(movierating):
    note = float(input("Digite sua avaliação para o filme 0 a 10:\n"))
    total += note

if movierating > 0:
   average = total / movierating
else :
   average = 0

print(f"A média das avaliações para o filme {moviename} é: {average:.2f}")
   


