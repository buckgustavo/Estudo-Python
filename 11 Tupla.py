# Tupla é mais limitada que lista, pois é imutável
# Tuplas são representadas por parênteses ()

Filmstupla = ("Star Wars", "Matrix", "Senhor dos Anéis", "Clube da Luta")   
print(type(Filmstupla))

# 1 Buscar os dois primeiros filmes tupla
print(Filmstupla[0:2])

# 2 Buscar o ultimo filme da tupla
print(Filmstupla[-1])

# 3 Buscar filmes ate determinada posiçao
print(Filmstupla[0:3])

# 4 Buscar filmes de uma determinada posiçao em diante
print(Filmstupla[2:])   

# 5 Recuperar um item da tupla pelo nome
print(Filmstupla.index("Star Wars"))    
print(Filmstupla.index("Matrix"))

