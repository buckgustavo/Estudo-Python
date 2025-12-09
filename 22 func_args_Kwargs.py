"""
Args são usados para quando nao sabemos quantos argumentos serao passados para a funcao
-Os argumentos sao passados como uma tupla
Kwargs sao usados quando nao sabemos quantos argumentos nomeados serao passados para a func
- Os argumentos sao passados como um dicionario 

"""

# 1
def sum(*numbers):
    sum_total = 0
    for n in numbers:
        sum_total += n
    print(f"Soma é {sum_total}")

sum(1, 2, 3, 4, 5, 6, 7, 8, 9)

# 2 Exemplo para apresentação de curso com kwargs
def presentation(**course):
    for key, value in course.items():
        print(f"{key}: {value}")    
print("Lista de cursos")
presentation(name="Programação em Python", workload=40, price=200.00)
presentation(name="Programação em Java", workload=60, price=300.00, level="Intermediário")
presentation(name="Programação em JavaScript", workload=30, price=150.00, level="Básico", platform="Udemy") 
