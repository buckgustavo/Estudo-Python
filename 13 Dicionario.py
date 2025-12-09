filmIception = {
         "titulo": "Inception",
         "ano": 2010,
         "imdb": 8.8,
         "genero": ["Action", "Adventure", "Sci-Fi"]
    }
print(filmIception)
print(len(filmIception))
print(type(filmIception))

# 1 Recuperar um elemenrto do dici0nario

print(filmIception["titulo"])
print(filmIception.get("ano"))

# 2 Buscar chaves do dicionario
print(filmIception.keys())

# 3 Buscar valores do dicionario
print(filmIception.values())

# 4 Buscar itens do dicionario com chave e valor
print(filmIception.items()) 

# 5 Adicionar um novo elemento ao dicionario
filmIception["diretor"] = "Christopher Nolan"
print(filmIception)

# 6 atualizar um elemento do dicionario
filmIception.update({"imdb": 8.7})
print(filmIception) 

# Remover um elemento do dicionario
filmIception.pop("diretor")
print(filmIception)

