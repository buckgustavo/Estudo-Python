# 1 Funçao para imprimir uma mensagem
def welcomee():
    print("Bem-vindo ao programa de gerenciamento de filmes!")

# for i in range(10):
#   welcomee()

def calculate_average():
    num1 = int(input("Digite quantas avaliações você quer fazer: "))
    total = 0
    for i in range(num1):
      note = float(input("Digite a nota do filme: \n "))
      total += note

    if num1 > 0:
      average = total / num1
    else :    
        average = 0
      
    return average

print(f'A média das avaliações é: {calculate_average():.2f} ')

# 3 cadastrar um filme
def create_movie():
    title = input("Digite o título do filme: ")
    director = input("Digite o diretor do filme: ")
    year = input("Digite o ano de lançamento do filme: ")
    genre = input("Digite o gênero do filme: ")
    
    movie = {
        "title": title,
        "director": director,
        "year": year,
        "genre": genre
    }
    
    print(f' título: {title}, diretor: {director}, ano: {year}, gênero: {genre}')
    return movie

create_movie()
create_movie()
