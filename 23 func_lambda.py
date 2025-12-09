# 1 funçao em potencia de um numero COM LAMBDA
power = lambda x: x ** 2

# funçao verifica se o numero é par
is_even = lambda x: x % 2 == 0

print(power(5))
print(power(9))
print(is_even(7))
print(is_even(30))

# 3 Funçaõ divide um numero por outro
divide = lambda x, y: x / y
print(divide(10, 2))
print(divide(15, 3))
print(divide(9, 0.5))

#4fUNÇÃO Q INVERTE UMA STRING
reverse_string = lambda s: s[::-1]
print(reverse_string("Hello"))
print(reverse_string("Python"))

# 5 Função que concatena dois textos 
concat = lambda a, b: a + " " + b
print(concat("Hello", "World"))
print(concat("Python", "Rocks"))

# 6 Funcionalidade relacionada as marcacçoes de filmes
movielist = ["Inception", "The Dark Knight", "Interstellar", "Pulp Fiction", "The Matrix"]
ratings = { 
    "Inception":[8,9, 10, 7, 9, 8.5],
    "The Dark Knight":[9, 10, 8.5, 9.5, 9],
    "Interstellar":[9, 8, 9.5, 8.5, 9],
    "Pulp Fiction":[ 9.5, 8, 9, 9, 8.5],
    "The Matrix":[8, 9, 9.5, 8.5, 9]
    }

# Função que calcula a média das avaliações de um filmeQ
average_rating = lambda movie: sum(ratings[movie]) / len(ratings[movie]) if movie in ratings else 0 
print(f"A média das avaliações dos filmes é:{average_rating("Inception"):.2f}")
print(f"A média das avaliações dos filmes é:{average_rating("The Dark Knight"):.2f}")
print(f"A média das avaliações dos filmes é:{average_rating("Interstellar"):.2f}")

