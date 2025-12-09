moviename = "top Gun"
MovieDescription = """
Top gun is a movie about, fighter pilots
"""
# string[inicio:fim] - indice 0 / indice final-1
# 1 buscar toda string atraves da primeira posicao

print(moviename[0:]) # do indice 0 até o final (deixar o da direita vazio faz sentido pois é ate o final)

# 2 Buscar stering ate ultima posição
print(moviename[:6]) 

#3buscar string da 3 ate a ultima posiçao
print(moviename[2:])

"""
string inicio:fim:passo
passo deterina o encremento."""

#4buscar string da 0 ate a ultima posiçao pulando de 2 em 2
print(moviename[::2])

#5 buscar strings nos indices impares
print(moviename[1::2])

#6 invertendo a string de tras pra frente
print(moviename[::-1])

print(moviename.upper())
print(moviename.lower())
print(moviename.capitalize())
print(moviename.title())
print(moviename.strip()) # remove espaços extras no inicio e no fim
print(moviename.center(10, '-')) # centraliza a string e preenche com o caractere escolhido
print(moviename.find('o')) # retorna o indice do caractere escolhido
print(moviename.replace('Gun', 'Bolsonaro')) # substitui o caractere escolhido por outro caractere
print(moviename.split(',')) # divide a string em uma lista





