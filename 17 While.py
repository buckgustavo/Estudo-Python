# Lista de filmes (diferença For e While)
movieslist = ["Titanic", "Avatar", "The Avengers", "Inception", "Interstellar"]

# 1 Interando valores de uma lista usando While
index = 0
while index < len(movieslist):
    print(movieslist[index])
    index += 1 # SEM += 1 ELE FICA EM LOOP INFINITO

# 2 Quando o requisito for atendido, saia do loop
index = 0
while index < len(movieslist):
    if movieslist[index] == "Titanic":
        break   
    print(movieslist[index])
    index += 1

# 3 Quando o requisito for atendido, pule para a próxima iteração
index = 0
while index < len(movieslist):
    if movieslist[index] == "Titanic":
        index += 1
        continue
    print(movieslist[index])
    index += 1

# 4 Avaliação do filme com While
moviename = input("Digite o nome do filme: ")
movierating = int(input("Digite quantas avaliações deseja fazer:\n "))

total = 0
count = 0 # semelhante ao index

while count < movierating:
    note = float(input("Digite sua avaliação para o filme 0 a 10:\n"))
    total += note
    count += 1
if movierating > 0:
   average = total / movierating
else :
   average = 0

print(f"A média das avaliações para o filme {moviename} é: {average:.2f}")



 