import pprint
filmsDict = {
    "inception": {
    "titulo": "Inception",
    "ano": 2010,
    "imdb":8.8,
    "genre":["Action", "Adventure", "Sci-Fi"]
  },
    "inter esterlar":{
    "yearReleasae": 2014,
    "imdb": 8.6,
    "genre":["Adventure", "Drama", "Sci-Fi"]
  },
    "the dark knight":{
    "yearRelease": 2008,
    "imdb":9.0,
    "genre":["Action", "Crime", "Drama"]
  },
    "interstellar":{
    "yearRelease": 2014,   
    "imdb":8.6,
    "genre":["Adventure", "Drama", "Sci-Fi"]
  },
} 

pp = pprint.PrettyPrinter(depth=4)
pp.pprint(filmsDict)

# 1 buscar uma informação no dicionario alinhado
print(filmsDict["inception"]["genre"])

# 2 adicionar um novo filme ao dicionario
filmsDict["the prestige"] = {
    "yearRelease": 2006,
    "imdb": 8.5,
    "genre": ["Drama", "Mystery", "Sci-Fi"]
}
print(filmsDict["the prestige"])

# 3 Excluir um filme do dicionario
del filmsDict["inter esterlar"]
pp.pprint(filmsDict)
 

