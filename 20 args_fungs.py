# 1 funçao imprime o nomecompleto
def full_name(name, lastname):
    print(f"Nome é: {name} {lastname}")

full_name("Antonio", "Fagundes")
full_name("Fernanda", "Montenegro")
full_name("Gloria", "Pires")

# 2 funcao para somar dois numeros
def sum_two_numbers(a, b):
    return a + b

print(f'a soma é: {sum_two_numbers(2, 3)}')

# 3 funcao com parametros default
def address(country="Brasil"):
    print(f"Eu moro em: {country}")

address()
address("Holnda")

# 4 função para avaliar filmes
def rate_movie(moviename, num_rating):
    total = 0
    for i in range(num_rating):
        rating = float(input(f"Digite a nota para o filme:\n "))
        total += rating

    if num_rating > 0:
        average = total / num_rating
    else:
        average = 0
    
    print(f'A média das avaliações para o filme {moviename} é: {average:.2f}')

rate_movie("Inception", 3)
rate_movie("Interstellar", 2)