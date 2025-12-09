""" 1 Fator vetorial de um numero
1 -> 1
2 -> 2 * 1 = 2
3 -> 3 * 2 * 1 = 6
"""

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
number = int(input("Digite um numero para calcular o fatorial: "))
print(f"O fatorial de {number} é: {factorial(number)}")

# consolidar com a soma total de um numero
def sum_numbers(n):
    if n == 0:
        return 0
    else:
        return n + sum_numbers(n - 1)   
    
number = int(input("Digite um numero para calcular a soma total: "))
print(f"A soma total de {number} é: {sum_numbers(number)}")
